# p137-stem-gate — the dialogue-editing & M&E / split-track plane

Instruments for pass 137. Plane sealed in `compose/predictions_pass137.md` (`3a9e7ab`) before the
first web search of the pass.

## `licence_law4.py` — supersedes `p136/licence_law3.py` by EXTENDING it

Imports law3 and intercepts only the two cases it gets wrong, so **no-regression holds by
construction**, not by re-measurement. Verified anyway: 36 prior-pass files, 0 disagreements.

Two defects, both measured in the hand this pass:

1. **BSD falls through to PROPRIETARY.** Every BSD licence file contains `All rights reserved`, and
   law3's reservation guard fires because it matches only MIT's and Apache's grant clauses. Measured
   on three rows **this KB already publishes**: `openexr` → "GRANTS NOTHING", `OpenColorIO` → UNKNOWN,
   `Netflix/vmaf` → UNKNOWN. **`135-R1` reproduced on a different licence family, in the direction
   that under-grants.**
2. **BESPOKE was defined but unreachable.** The Fraunhofer FDK MPEG-H licence grants royalty-free
   copyright and withholds **all** patent claims (Via LA pool). law3 said PROPRIETARY/"grants
   nothing" — right flag, wrong reason, and the reason is the commercial point.

Order matters, and is asserted in the code: the no-patent test runs **before** the BSD test, because
Fraunhofer's section 2 opens with BSD-shaped words (`Redistribution and use in source and binary
forms ... are permitted without payment of copyright license fees`) and a prefix match alone reads it
as BSD-2.

```
python3 -I licence_law4.py corpus/*.txt      # exit 0 iff every predicted delta is 0
```

## Byte prediction is a MODIFICATION DETECTOR, never an identity test (`136-R2`)

A delta means **read the file**. Pass 137 adds a fourth resolution class beyond pass 136's typography
and rider: the **UNRENDERED TEMPLATE** — `kwatcharasupat/bandit` is −452 B because its Apache APPENDIX
still contains the literal cookiecutter variables `{{ year }}` and `{{ organization }}`, so the file
never names its own licensor. Sections 1–9 are intact and genuine Apache-2.0.

## `verify_repos.sh`

Reads repo slugs on stdin, decides each with `git ls-remote --exit-code`, prints a present/absent
tally. `curl -sI` has been unusable as a verifier for **18 consecutive passes** (403 for everything),
and `gh api repos/{owner}/{repo}` is 403 for out-of-scope repositories (`135-R3`). A census must
include a **known-absent control** or a broken channel is indistinguishable from an empty plane.

```
./verify_repos.sh < census_repos.txt
```

## The 20 dB finding this directory exists to make reproducible (`137-R4`)

```
Wavefront-Labs/skills-library :: sound-design/m-and-e-mix.md   "residual under about -60 dBFS"
alexeymohr/FinalPass         :: src/finalpass/null_test.py:32   DEFAULT_NULL_THRESHOLD_DBFS = -40.0
```

The craft document specifies the acceptance threshold; the only tool that implements that exact test
defaults to 100× more residual energy. Reconciliation is one flag — see `Pattern 380`.
