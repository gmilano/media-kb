---
industry: media
region: Global
updated: 2026-12-27
---

# Pass 176 — predictions, sealed before the first search

> **Plane: the UNCOVERED-ROW plane.** Pass 175's nomination 1 did not ask for a finding, it issued a
> **bill**: `make gate` has printed `ACCUSATIONS: 0` five times over an oracle that is the **pass-170
> fingerprint**, and `make coverage` measures **18.3 %** of catalogued slugs absent from it — **65.6 %**
> of those added in the last ten passes, a **3.78×** recency gap. This pass pays the bill by reading
> the absent rows, and takes nominations **1, 2, 3 and 4**.
>
> **Measured before sealing, on a fresh full non-shallow clone** (order of operations, eighth
> consecutive pass — procedure, not event): `add_repo access:"push"` → full clone (`0f68c98`,
> `is-shallow=false`, 236 commits) → `make hooks` → `make gate` → `make asof` → `make scope` →
> `make term` → `make coverage` → `make sat` → `make novel` → **this seal commit** → first search.
>
> - `make hooks`: SOURCE / INSTALLED / EXECUTABLE on `p170-symmetric-grant/pre-commit` (1,981 B).
> - `make gate`: exits 0, **DEFECTS: 0 / ACCUSATIONS: 0** over **5,165 rows** (oracle 2,888 repos,
>   **285 withheld NEEDS-TEXT**, 76 CC-ABSTAIN, 3 WAIVED, 113 multi-repo skipped, 962 correction rows,
>   136 qualified cells, 1 unaligned). **Seven rows more than pass 175 examined, and the oracle behind
>   the verdict is unchanged — which is the whole of `175-P6`, now restated as a bill rather than a
>   rate.**
> - `make asof`: exits 0, **AS-OF ACCUSATIONS: 0** — 52 claims, 0 file-level, 650 rows attributed,
>   **1 of 650 (0.2 %)** postdating.
> - `make scope`: **40 of 52 claims overreach**; in-section **650 / 1**; by overreach **6,639 / 3,888**
>   — **100.0 %** of pass 171's figure is overreach; widest span **1,042 rows**.
> - `make term`: baseline **3,889**, section-bounded **1**, marker-bounded **3,857**, both **1** — the
>   `## ` heading buys **3,888 rows (100.0 %)**, the markers buy **0**. `173-R4` holds on re-run, now
>   for the third consecutive pass, and the gain has risen by 1 because pass 175's own appends widened
>   every unterminated claim above them, exactly as `172-P2` predicted they would.
> - `make coverage`: census **4,289**, oracle **3,504**, absent **785 (18.3 %)**, containment control
>   **0**, recency ratio **3.78×**. ⚠️ **A re-derivation from `census_slugs.txt` alone returns 4,284 and
>   780**; the 5-row difference is slugs `gapdist.py` reads from the content files and the committed
>   census does not carry. **This pass works the 780 it can name and prints the discrepancy rather than
>   quoting the rounder number** (`172-D2`).
>
> **`make sat` RE-RUN AFTER pass 175's writes: 27 of 27 ALREADY HELD (100.0 %), controls printed**
> (`Article 50` → **290**, an invented directive → **0**). **This is the tool working, not a
> contradiction** — its own docstring predicts it, and the published 88.9 % is the pre-write figure.
> ⚠️ **But it means `make sat` is now a CONSTANT: its 27 probes are pass 175's probes, hardcoded. An
> instrument that can only return 100 % has stopped measuring.** `Pattern 511` says re-point one level
> down; this pass is required to re-point the probe list in the CALL PATH (`166-R2`), not in prose.
>
> **Nomination 1 of pass 175 is honoured before the seal: `make novel` was run over all six
> nominations.** Result: **2 of 6 flagged — nominations 5 and 6** (*"secondary sources disagree about"*,
> *"population boundary nobody printed"*), and **both are restatements BY CONSTRUCTION** — 5 is the
> standing `152-R0` refusal and 6 is the carried unusable-token list. **The tool's false-positive class
> reproduces exactly, a second consecutive pass.** Layer 2 on this pass's claim terms:
> `grant-by-reference` → **7 in 4/8 files**, `source-available` → **110 in 8/8**, `fingerprint` → **101
> in 8/8**.
>
> 🥇🥇 **`176-D1`, FOUND BEFORE THE SEAL AND IN MY OWN ADVISOR: `make novel`'s layer 2 is
> CASE-SENSITIVE on the query and case-FOLDED on the corpus, so an UPPERCASE claim term reads as
> ABSENT.** `--token=NOASSERTION` returns **token×0** beside **raw substring ×1,534**; `PolyForm` → **0**
> beside **70**; `BUSL` → **0** beside **49**; `SSPL` → **0** beside **11**. Lowercased, the same probes
> return **1,524 / 69 / 7 / 10**. ⚠️ **The terms this defect silences are exactly the licence
> identifiers this KB writes in capitals — which is to say, the claim terms of nominations 3 and 4.**
> And the inverse is in the same line: `commons` returns **token×355** beside **raw substring ×265**,
> because the raw counter lowercases the QUERY and not the CORPUS. **Two counters, broken in opposite
> directions, printed side by side — and the only reason the defect is visible at all is that `168-R1`
> made the tool print both.** A single-number advisor would have reported `0` and been believed.
>
> **Channel facts established before sealing, and one of them overturns a carried fleet rule.**
> - 🥇🥇 **`curl -sI` WORKS in this session, and the trap is reading the FIRST status line.** Through
>   the agent proxy it prints **two**: `HTTP/1.1 200 Connection Established` (the proxy's CONNECT) and
>   then the origin's real status. A known-404 object prints `200 Connection Established` followed by
>   `HTTP/2 404`. **A sibling KB has carried "`curl -sI` is unusable as a verifier, 403 for everything"
>   for fourteen passes; here the verifier is fine and the READER was wrong.** An invented host is
>   refused by the proxy with its own message and `exit 0` — so `165-R14` applies to the FIRST line,
>   not to the tool. **This pass uses `-o /dev/null -w '%{http_code}'`, which returns the origin status
>   only.**
> - `gh api repos/⟨slug⟩` and `repos/⟨slug⟩/license` both fail **CLOSED at 403** with the
>   per-repository SCOPE message, for a live repository — `174-R3` / `168-R5`, **sixth reproduction**.
>   **`…/license` would have made this entire pass a single API call per slug; it is not a channel
>   here, and that is stated rather than worked around.**
> - 🥇 **`search/repositories` `repo:` 422s for a LIVE repository and for an INVENTED one with a
>   byte-identical body, while answering `1` for a third live repository.** `repo:ErsatzTV/ErsatzTV` →
>   **422**; `repo:zarquon-bd/zarquon-bd` → **422**; `repo:rclone/rclone` → **1**. **Pass 175 printed
>   only the positive control; with the NEGATIVE control beside it the 422 is proved to carry no
>   information about existence at all** (`174-D3`, now with both controls).
>
> **Populations fixed before sealing — outcomes are not.**
> - Absent slugs this pass can name: **780**.
> - Bare `NOASSERTION` licence cells in the two trending tables (cell is *exactly* `NOASSERTION`):
>   **26 distinct slugs**, of which **3** are absent from the oracle. Corpus-wide the string occurs
>   **1,534** times across eight files, **overwhelmingly in ADJUDICATED prose** — the bare-cell
>   population is the measurable one and it is **26**, not 1,534.
> - Oracle rows under 1,500 B: **1,730**, of which **1,360 are MIT-titled and self-quoting**. An
>   offline title-line screen for a family whose canonical text CANNOT fit in the file's bytes returns
>   **40 candidates: 19 CC, 9 POINTER, 7 GPL, 4 Apache, 1 LGPL** — and **0 source-available**.
>
> **Noise series.** `rotation.json` carries `media: 198` and `noise_series_next: 497`; the maximum
> actually published in these files is **`#685`** (`Trend 838`). Per gaming's measured rule this pass
> publishes from **max(field, local maximum READ IN THE FILES) + 1 = `#686`**, never from the field
> alone. Continuations read before sealing: `Trend 838`, `Pattern 511`, `175-R6`, `175-D6`.

## The sealed lines

| id | claim | falsifier |
|---|---|---|
| `176-P1` | 🥇🥇🥇 *(nomination 1, clause 1)* Re-fingerprinting the **780** absent slugs produces **≥ 1 ACCUSATION** against a currently published licence cell. | 0 accusations — the uncovered rows are clean, the gap is bookkeeping rather than correctness, **and that is publishable, because it would be the first evidence that curated rows are right WITHOUT the gate.** |
| `176-P2` | *(nomination 1, clause 2)* **≥ 50 of the 780** carry no licence file at all, at any swept spelling, on the resolved trunk. | < 50 — then absence from the oracle tracks something other than absence of a grant. |
| `176-P3` | 🥇🥇 *(own axis, sealed AGAINST nomination 1's framing)* The accusations do **NOT** concentrate in the `NOASSERTION` class: **≤ 1** accusation is a bare `NOASSERTION` cell, because only **3 of the 780** absent slugs carry one. **The recency hole and the `NOASSERTION` hole are DIFFERENT holes and nomination 3 cannot be used as evidence for nomination 1.** | ≥ 2 `NOASSERTION` accusations among the absent — the two populations are one population and should be swept as one. |
| `176-P4` | *(nomination 3)* **≥ 10 %** of the **26** bare `NOASSERTION` cells — i.e. **≥ 3** — resolve to an **EXPLICIT REFUSAL** on a file read, and **≥ 1** resolves to a **PERMISSIVE grant** the pipeline failed to detect: the cell is wrong in **both** directions. | < 3 refusals, which bounds `175-R3` to the two already found. |
| `176-P5` | 🥇🥇 *(own axis, sealed AGAINST nomination 4, clause 2)* The grant-by-reference sweep finds **0** files naming a **SOURCE-AVAILABLE or NON-OSI** licence (PolyForm, BUSL, Elastic, SSPL, Commons Clause) — **against the nomination's own ≥ 5 bar** — because the offline title-line screen over all **1,730** sub-1,500 B rows returns **0**, and a licence a file does not quote is still a licence a file NAMES. | ≥ 5 — then the title line is not where a source-available licence announces itself, and every sub-band row needs its body read. |
| `176-P6` | *(nomination 4, clause 1)* **< 40** confirmed grant-by-reference files over the oracle — against the nomination's **≥ 40** bar — and **≥ 5 of the 9 POINTER candidates are `175-D1` FALSE POSITIVES**: a URL inside a copyright line of an otherwise complete grant. | ≥ 40 confirmed — the class scales and `175-R2` generalises past the withheld population. |
| `176-P7` | *(nomination 2)* The Reuters Institute figure for C2PA carriage is obtainable from a primary host while **EUR-Lex remains unreachable** — the **41st** consecutive pass of that debt, i.e. the RATE is gettable and the ARTICLE is not. | EUR-Lex answers and `Art. 111(4)` is read — **which ends a 40-pass debt and must be stated as such**. |
| `176-P8` | The instrument breaks **≥ once MORE than `176-D1`**, which was found before this seal, and the KB is right wherever it accuses — a **TWENTIETH** consecutive pass. | zero further breaks — which on this KB's record would itself be the finding. |
| `176-P9` | **LATAM is not the thinnest region on every axis** — a **SIXTEENTH** consecutive pass, scored per axis. | LATAM last on every axis measured. |
| `176-P10` | ≥ **5** new agents verified by **reading a licence file**, and **≥ 1** is published somewhere with a licence that disagrees with its own file. | < 5 verified, or 5 verified with zero third-party disagreement. |

**Scoring rule, unchanged:** a prediction is HIT only if every clause holds; one clause failing is a
SPLIT, not a HIT. `152-R0` stands — this pass may BUILD and may not PUBLISH outward.
