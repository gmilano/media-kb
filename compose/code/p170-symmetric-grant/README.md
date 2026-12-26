# Pass 170 — the SYMMETRIC-GRANT plane

## What is here

| file | what it is |
|---|---|
| `oracle_gate4.py` | the licence gate, **symmetric** since this pass. Accuses in three directions (over-claim, under-claim, mis-name), abstains on Creative Commons (`170-R6`), reads titles before bytes (`170-R2`) |
| `adjudicated.tsv` | committed waivers. Each names the MECHANISM and is **printed in full on every run** — a silent skip is a lie to the next reader |
| `pre-commit` | the installed hook (`scripts/HOOK_SOURCE` points here) |
| `orphan_check.py` | fence-aware placeholder/orphan row detector. 18,253 rows, 0 orphan, 0 placeholder |
| `licverify.sh` | licence-by-file verifier: 14 spellings × 2 branches, grant verb matched **whitespace-normalised** (`167-R5`) |
| `cited_repos.txt` | the 25 repositories this pass cites, for the link-rot census (25/25 alive, 0.0 %) |
| `kr_art31_mirror1.txt`, `kr_art31_mirror2.txt` | **Article 31 of the Korean AI Basic Act**, as fetched from two independent mirrors. Identical to one character after whitespace normalisation |

## Running it

    make gate        # repair gate + symmetric oracle gate
    make gate-asym   # the pass-166..169 predicate, and the no-withholding variant

## The result this directory exists to record

The gate ran for four passes reporting `DEFECTS: 0`. That was a property of its **predicate**, not
of the catalogue: it could only fire where a row claimed permissive and the files carried copyleft.
Made symmetric on the same corpus in the same run it produced **28 accusations**, of which **3 rows
across 2 repositories were genuinely defective** — the first upheld licence defects in 170 passes.

    170-D1  mosys/opentrackio-cpp    published MIT; relicensed to Apache-2.0 (NOTICE records it)
    170-D2  ColinGPT9/clips-studio   published AGPL-3.0; is Apache-2.0, and the row's prose
                                     warned clients off a hosted service Apache-2.0 PERMITS

Both corrected in place. **Never restore the one-directional predicate.**

## The caution for whoever runs this next

**Most accusations are the oracle's fault, not a row's.** Of 28, **25 were false**, and this KB was
right in every one. Before editing a cell, check whether the licence file carries a **title** this
gate cannot name (`170-R1`/`170-R2`) — twelve false accusations came from an 11–12 KB Eclipse,
Educational Community or bespoke vendor licence being read as `Apache-2.0` **by length**.
