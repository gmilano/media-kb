# `p139-mx-stem-gate` — instruments for the music-editorial / MX-stem plane

Pass 139. Plane: **music editing & the MX stem**. Envelope `compose/predictions_pass139.md`,
sealed in commit `226a8b2` before the first search.

## What is here

| File | What it does |
|---|---|
| `census_repos.txt` | The 26 repositories censused, **plus** `gmilano/mx-stem-kb-control-absent`, a deliberate known-absent control. |
| `verify_repos.sh` | Existence by `git ls-remote --exit-code`. **26 PRESENT / 1 correctly ABSENT.** |
| `fetch_licence.sh` | Reads licence files **out of a clone**. Inherited from `p136` unchanged. |
| `corpus/` | The 26 licence files as served, one per repository. |
| `licence_law6.py` | Extends `p138/licence_law5.py`. Adds the **ISC** family and the **scope-preamble gate**. |

## Why `curl -sI` is not used

403 for everything through this session's proxy, **20th consecutive pass**. `WebFetch`
likewise, 20th. `repos/{owner}/{repo}/license` and `/contents` are refused for any
repository outside the session's authorized set. **`git ls-remote` decides existence; a
clone is the only route to a licence file.**

## `licence_law6.py` — what pass 139 added and why

**1. ISC.** `law5` returned `UNKNOWN` for `librosa/librosa` — 10,438★, badge `ISC`, 766 B,
**the cornerstone analysis library of this entire plane**. ISC is OSI-approved and
permissive. Two properties hid it: its title is a **markdown heading** (`## ISC License`),
and its grant verb is `Permission to use, copy, modify, and/or distribute`, which is
neither MIT's nor BSD's. Sixth consecutive pass in which this instrument failed in the
**under-granting** direction — but it returned `UNKNOWN`, not `GRANTS NOTHING`, so
`138-R3` held: the defect cost a read, not a grant.

**2. The scope-preamble gate (`139-R1`).** Two repositories in 26 carry a **verbatim,
unmodified permissive grant** preceded by prose that narrows **what the grant covers**:

| Repo | ★ | Badge | Grant clause | What the preamble does |
|---|---|---|---|---|
| `Anjok07/ultimatevocalremovergui` | 28,285 | `NOASSERTION` | MIT, verbatim | **Excludes the models.** "This license covers the UVR code only … Models are not part of UVR: each model belongs to its authors, and its license is shown in the Download Center." |
| `CPJKU/madmom` | 1,754 | `NOASSERTION` | BSD-2-Clause, verbatim | **Splits by file extension.** `.py/.pyx/.pxd/.c` → BSD-2-Clause; `.npy/.npz/.h5/.hdf5/.pkl/.mat` → **CC BY-NC-SA 4.0, NonCommercial.** |

Neither is visible in the badge. Neither is visible in the grant clause. Both are visible
in **one cheap measurement — the number of lines before the grant verb.**

```
 23  MIT           Anjok07_ultimatevocalremovergui   <-- narrows
 17  BSD-2-Clause  CPJKU_madmom                      <-- narrows
  4  MIT           x13 canonical short-form files
  4  ISC           librosa_librosa
  3  BSD-3-Clause  idlesign_deflacue
 -1  GPL / BESPOKE  (no recognised grant verb — excluded for free)
```

**The gap from 4 to 17 is empty.** Threshold `>8`. On this corpus: **2 flagged / 2 narrowed,
0 false positives over 20 short-form files.** 🔴 The gate **flags, never denies** (`138-R3`).

**Falsifier, stated:** a short-form permissive licence with >8 lines of preamble that does
**not** narrow the grant, or a repository that narrows the grant in ≤8 lines.

## No-regression, and what the gate found looking backwards

**78 inherited corpus files** (passes 133–138) re-run through `law6`: **0 class
disagreements** with `law5`. The gate raised **one** flag on already-published rows —
and it is a **correction in the generous direction**:

**`DanielSWolf/rhubarb-lip-sync`** (pass 136's corpus, MIT, 27,808 B, preamble 15). Its
preamble does not take anything away; it **gives the output away**: *"When you run Rhubarb
Lip Sync on an audio file, the resulting lip sync data belongs to you alone … if you use
[it] in the production process of a video game, an animated cartoon, or a similar product
that doesn't ship with lip sync functionality, you don't even have to care about the MIT
license."*

🥇 **So all three scope preambles found to date — two narrowing, one widening — answer the
same question, and it is not the question a licence census asks.** They are about **who owns
what the tool PRODUCES**, as distinct from the tool. On a plane whose deliverable is emitted
by a model, that is the only licence question that decides whether a client can ship, and
**neither the badge nor the grant clause contains it.**

## How the first version of this gate failed, recorded so the next pass does not repeat it

The census that set the original threshold was written in `awk` using `IGNORECASE` — a
**GAWK extension that `mawk` silently ignores**. It reported 40 and 71 for the two narrowed
files and 703/693/504 for the GPL texts: numbers measuring the first *lowercase* occurrence
of a grant verb, which is nothing at all. The defect surfaced **only because the gate then
failed to fire on two files already read by hand.**

✅ **The hand-read was the positive control.** Without one, *a gate that never fires* and
*a corpus with nothing to find* are the same observation — pass 134's twelve manufactured
absences in a new costume, and the seventh consecutive pass in which this KB's own
instrument broke in its hand.
