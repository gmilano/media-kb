# p177 — the UNREPRODUCIBLE-DENOMINATOR plane

Pays pass 176's nominations 1, 3 and 4, re-derives the population behind nomination 2, and finds
that **two of the three denominators pass 176 set bars against cannot be rebuilt from anything
committed**.

## What ran

| script | what it does | result |
|---|---|---|
| `silence.py` | nomination 3: for the 597 slugs with no grant file, is the published licence **cell** a claim or a silence? Reads the PROSE, never the census (`172-R3`). Zero network. | **88 absent · 440 silent · 69 positive** — clause 1 HIT at 528, clause 2 refuted at 69, and the 69 are **not defects** |
| `crossprobe.py` | `177-R2`: re-probes the 597 at **8 spellings absent from pass 176's 31**. Trunks reused from the committed fingerprint; no `ls-remote` re-spent. `175-D4` armed. | **4,744 probes · 404×4,735 · 200×9 · 429×0** → **9 grants recovered**, incl. `Zulko/moviepy` |
| `novel_history.py` | nomination 1: the advisor over 30 passes of nomination sections, with `176-R2` closed in code (self-section dropped, hits classified PRIOR / LATER / OTHERFILE) | **18 of 30 flagged** — and the hand-read says the dominant cause is deliberate carry-forward |
| `date_audit.py` | nomination 4: classifies every `2026-12-02` citation as SCOPED / MIS-SCOPED / BARE | **176 occurrences** (not 178) — 64 scoped · 11 mis-scoped · **101 bare** |
| `verify_new.py` | verifies this pass's candidate rows by reading the licence file over the **generated 85-cell cross product** (`Pattern 516`) | **13 of 13 read**, incl. a 9,572 B bespoke source-available licence under a `NOASSERTION` badge |

## Channel facts, measured this pass

- **`curl -sI` is usable here**, but only via `-o /dev/null -w '%{http_code}'`: the agent proxy
  prints `HTTP/1.1 200 Connection Established` **before** the origin's status line. Carried forward
  from p176's README and re-confirmed.
- `eur-lex.europa.eu` and `www.ebu.ch` → **`connect_rejected`, HTTP 403, "this session's network
  settings don't allow this host"** (EUR-Lex: 42nd consecutive pass). `api.github.com` and
  `raw.githubusercontent.com` → **200**. Both controls printed (`168-R1`), never read as 404
  (`165-R14`).
- `search/repositories` remains the only working channel for stars and last-push;
  `gh api repos/⟨slug⟩` is **403 per-repository scope** (`174-R3`, seventh).

## Defects this pass introduced or found, and what happened to them

- **`177-D1`** — `make accuse` read `bodies/refingerprint.json`, which is **gitignored**, while the
  byte-identical artefact is committed at `json/refingerprint.json`. **The target could not run in a
  fresh clone, and it produced pass 176's published figure.** Repaired (one word); returns **196**,
  exactly pass 176's post-write number. `167-R11`, inside the instrument built to audit the oracle
  `167-R11` caused this KB to build.
- **`177-D2`** — `date_audit.py`'s first classifier treated *"machine-readable marking"* as a duty
  other than Art. 50(2). **Machine-readable marking IS Art. 50(2).** The regex encoding the exact
  distinction the audit exists to draw had the distinction backwards; ~5 of 11 flags were false.
  Corrected by hand-reading all 11 and publishing **2** as genuinely loose.
- **`ANDA` as a probe** — 2,369 raw substring hits (*demanda*, *standard*, *andando*) against **3**
  word-bounded. Caught before publication.

## Not run, and said so

**The 287.** Re-deriving nomination 2's "92" produced **287**, and the 287 were **not read** — the
budget went to `177-R2`, which that re-derivation opened. `177-P3` clause 2 is scored **unpaid**,
not vacuous, and is re-nominated as pass 178's nomination 1.

## Build artefacts

`bodies_cross/` and `bodies_new/` hold fetched third-party licence text and are **gitignored**, per
`.gitignore`. ⚠️ **Every number this pass publishes from them is also committed as JSON beside the
script** (`crossprobe_found.json`, `crossprobe_codes.json`, `verify_new.json`, `silence.json`) —
which is `177-D1`'s lesson applied to this pass's own outputs.
