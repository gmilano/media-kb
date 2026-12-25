# `p138-adr-gate` — the ADR cue-sheet consent gate, and the titleless-MIT repair

**Plane:** ADR, looping & the re-recorded principal performance (pass 138).
Predictions sealed in `../predictions_pass138.md` (`b32dd38`), pushed before the first search.

## What is here

| File | What it is |
|---|---|
| `licence_law5.py` | The licence law, extending `p137/licence_law4.py`, which extends `p136/licence_law3.py`. Adds **one** interception: the **titleless MIT**. |
| `census_repos.txt` | The 18 repositories censused this pass **plus one deliberate known-absent control**. |
| `verify_repos.sh` | URL verification by `git ls-remote --exit-code`. |
| `corpus/` | The **9 licence files read out of clones** this pass, byte-for-byte as published. |

## The repair, and why it is the first safe failure in six passes

`iluvcapra/pycmx` is MIT by badge, MIT by grant clause, and **1,056 B** — which is **13 B
below the floor** of the formula `137-R6` published (`MIT = 1,057 B + len(holder)`, minimum
1,057 at zero holder length). Its `LICENSE` has **no `MIT License` title line**; byte 0 is the
copyright line. law3 charges `lines[0]` as a title *and* as a copyright line, so the copyright
line is counted twice and the base still carries a title block's two newlines. law4 inherits
this and predicts 1,089 B: **−33**.

Decomposition against a canonical sibling by the same holder (`iluvcapra/bwavfile`, MIT **with**
a title, 1,068 B):

```
pycmx = bwavfile − len("MIT License\n") − len("\n") + len(".")
      = 1068     − 12                   − 1         + 1       = 1056   EXACT
```

🟢 **But law4 did not silently misclassify it.** It returned class `MIT` — the grant clause
matched, the reservation guard did not fire — and printed `−33 READ IT`. **The class was right;
only the arithmetic was wrong, and the arithmetic announced itself.** That is `138-R3`: once
classification is done by **grant clause** and byte arithmetic is demoted to a **checksum**, a
defect in the arithmetic costs a read, not a licence. Five consecutive passes found this
instrument failing in a direction that **destroys a grant**; this is the first pass where it
failed in a direction that merely **asks a question**.

## Measurements

```
$ python3 -I licence_law5.py corpus/*.txt
  9 files, 9 EXACT  (4 MIT, 1 MIT-titleless, 1 BSD-2-Clause, 3 BSD-3-Clause, 1 Apache-2.0)
```

**No-regression, by construction and by measurement:** law5 imports law4 and intercepts only the
titleless case, so inherited behaviour cannot change. Verified anyway over the **60 stored corpus
files** of passes 134–137: `diff law4 law5` = **0 disagreements**.

**Catalogue audited before the world (`137` debt #2, discharged):** run over this KB's own
published rows, law5 classifies `corpus_bsd_OpenColorIO` (1,485 B) → BSD-3-Clause,
`corpus_bsd_openexr` (1,501 B) → BSD-3-Clause and `corpus_bsd_vmaf` (2,833 B) →
**BSD-2-Clause-Patent, "express patent grant — rarer and STRONGER than plain BSD."** law3 called
all three **"GRANTS NOTHING."** ✅ **The rows were always right. The instrument is now right too.**

**URL verification:** 19/19 decided by `git ls-remote --exit-code` — **18 PRESENT** plus
`gmilano/adr-looping-kb-control-absent`, which correctly reported **ABSENT**.

🔴 **Channel limits measured this pass, stated so they are not re-discovered:** `curl -sI` is
unusable as a verifier (**19th pass**), `WebFetch` unusable (**19th pass**), and the
per-repository REST endpoints (`repos/{o}/{r}/license`, `/contents`) are **refused for every
repository outside this session's authorized set** — so on this channel a licence **cannot** be
fetched by API and **must** be read out of a clone. That is not a limitation; it is this KB's own
rule (`never by badge`) enforced by the transport.
