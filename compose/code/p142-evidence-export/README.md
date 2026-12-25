# p142-evidence-export — `Pattern 392` step 6, BUILT

**What this is.** Pass 141 discharged `G66-7` by producing the voucher of record as a *query
result* (`Pattern 399`). A query result is not evidence: it is not signed, not dated, and speaks
no vocabulary a provenance verifier recognises. This directory closes that gap and measures
exactly what the closure costs.

## Run it

```sh
python3 -I export_evidence.py     # rebuilds the pass-141 DB, adds ONE column, signs the export
python3 -I vocab_gap.py           # the two-way gap between columns and vocabulary terms
python3 -I verify_export.py       # independent verifier: reads out/ only, no DB, no network
```

`output.txt` is the transcript of the run that produced `Patterns 404`–`408`.
`out/` **is committed**, because the committed triple (`.canonical`, `.sig`, `.pub`) is
independently verifiable by anyone who clones this repository. The signing key is generated per
run, so re-running `export_evidence.py` replaces all four files with a new, self-consistent set.

## What it establishes

| Claim | Result |
|---|---|
| The consent field validates against a **published** vocabulary | ✅ `fcc.consent_request@1`, **0 invented terms** |
| `Pattern 400`'s three bargained duties expressed in SQL | ✅ 3/3, on the pass-141 schema **+ 1 column** |
| Each duty **fails** when breached (negative controls) | ✅ 3/3 controls FAIL as required |
| The export verifies **offline**, and tamper is detected | ✅ Ed25519, 64 B, no network, no C2PA tooling |

## What it does NOT establish

🔴 **This is not a C2PA manifest.** `c2patool` is **ABSENT** in this environment and `c2pa.org`
and `spec.c2pa.org` **do not resolve** (`Pattern 403`'s DNS probe, re-run this pass). No C2PA
validator has seen this file. The export uses C2PA **terms** (`c2pa.created`, the IPTC
`digitalSourceType` URI) as strings, and declares `external.manifest: "none"` rather than
claiming one. **The C2PA limb of `Pattern 392` step 6 is met at the level of VOCABULARY only,
and that is stated in the artefact itself.**

🔴 **A schema that validates is not a consent that holds.** Of 23 fields written, **3 came from
the database**, 11 were derived from the single string `replica:none; stills:promo_only`, and
**9 the voucher cannot supply at all**. Two of the nine — `territories` and `valid_until` —
defaulted to the **widest** and **longest** reading available. See `Pattern 405`.

## The instrument break, caught by a control and not by the happy path

**v1 of duty D3 asserted the wrong direction.** It tested
`(engaged + replicated) <= vreq_MinCount` and returned **PASS** for a row with **one** engagement
against a bargained minimum of **120** — it rewarded exactly the under-hiring the clause exists
to prevent. v2 asserts the clause as written and distinguishes **`NOT-ENGAGED`** (no replica
booked) from **`PASS`**, because a duty that never fired is not a duty that was met. The error
was invisible on the happy path and visible immediately under a negative control. `Pattern 406`.

## Provenance of the vendored files

`vendor/` holds **byte copies**, not transcriptions. `vendor/PROVENANCE.txt` records the exact
commit of each source. The FilmCrewCodex schemas are **Apache-2.0** (11,358 B `LICENSE`, `NOTICE`
preserved). The CAWG CDDL carries the DIF licence: **W3C Patent Policy (2004) for the
specification text, Apache-2.0 only for sample code**, with the Patent Policy prevailing on
conflict — **which is not the same thing as "Apache-2.0, vendorable", and `Pattern 392` said it
was.** See `Pattern 407`.
