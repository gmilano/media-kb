---
industry: media
region: Global
updated: 2026-12-27
---

# Sealed predictions — pass 177 (the UNREPRODUCIBLE-DENOMINATOR plane)

> Committed **before the first web search of this pass**, in its own commit, per the convention this
> KB has kept since pass 98. Scoring rule (`176` scorecard): a prediction is **HIT only if every
> clause holds**; a clause that cannot be tested is scored **HIT-VACUOUS**, never HIT.

## Facts measured BEFORE the seal (zero network, or channel probes only)

These are recorded here so that nothing below can be read as having been predicted after the fact.

- 🔴 **`177-D1` — `make accuse` does not run in a fresh clone.** `accuse.py` reads
  `compose/code/p176-uncovered-row/bodies/refingerprint.json`; `bodies/` is in `.gitignore`. The
  **identical 1,073,784 B artefact is committed** at `…/json/refingerprint.json`. One-word path
  repair applied this pass. **This is `167-R11` — "a gate that only works in the container that
  built it is not installed, it is remembered" — reproduced in the instrument built to audit the
  oracle that `167-R11` caused this KB to build.** Pass 176's nomination 3 priced it "Cheap … Zero
  network calls" and named the ignored copy.
- ✅ After repair, `make accuse` returns **196 cells agreeing** — **exactly pass 176's post-write
  figure**, so the artefact and the content files are in step. 1 accusation raised (`jgm/pandoc`),
  which is `176-D2`'s known `COPYRIGHT`-over-`COPYING.md` spelling precedence, **unfixed in
  `refingerprint.py`** and carried knowingly.
- `make gate`: **5,165 rows examined, 4,194 repos, DEFECTS 0, ACCUSATIONS 0** — unchanged, and
  `175-P6` is therefore **still unpaid** going into this pass.
- `make coverage`: **785** of **4,289** catalogued slugs absent from the oracle (**18.3 %**);
  3.78× recent/old. (Pass 176 wrote 780; the census has grown by its own appends.)
- Channel, re-confirmed from `p176` README and honoured below: **`curl -sI` is usable here** if and
  only if the first status line is discarded — the agent proxy emits
  `HTTP/1.1 200 Connection Established` *before* the origin status. Use
  `-o /dev/null -w '%{http_code}'`. `gh api repos/⟨slug⟩` is **403 per-repository scope** (`174-R3`);
  `gh api …/contents` is not a retrieval channel (`157-R3`).

## The predictions

| id | claim | bar / falsifier |
|---|---|---|
| `177-P1` | **Nomination 1.** Re-running the (already `176-D1`-fixed) advisor over the nomination sections of the last 30 passes flags **≥ 5** nominations that asked for material this KB already held, and **≥ 1** of those produced a published headline. | Falsifier: **< 5**, which bounds `174-R1` to the three instances now known. Both counters printed; hand-check kept (`176-R2`). |
| `177-P2` | **Nomination 3, the 597.** **≥ 400** of the 597 slugs with no grant file at 31 spellings carry a licence cell that is `?`, `NOASSERTION` or absent — the catalogue is already silent where the repository is silent — **and ≤ 20** carry a positive licence-family claim. | Falsifier: **≥ 50** positive family claims over repositories with no grant file — the **first real correctness defect** this gap has produced, reversing `Trend 839`. |
| `177-P3` | **Nomination 2, the 92.** The population `176-D5` named as **92** is **not reconstructible from the committed artefacts**: re-deriving "sub-1,500 B oracle rows whose title line names no licence family" from `p167-ownership/multi_hits.tsv` yields **> 150**. Clause 2: reading **≥ 25** of them finds **≥ 2** explicit prohibitions. | Falsifier for clause 1: a derivation landing in **85–99**, i.e. the 92 reproduces and my re-derivation is the broken one. Clause 2 falsifier: **< 2** prohibitions, bounding the SMPTE finding to SMPTE. |
| `177-P4` | **Nomination 4, the 178.** The nomination's denominator does **not** reproduce: `2026-12-02` occurs **≠ 178** times in the eight content files. Clause 2: **≥ 20** of those occurrences frame it as the deadline for a duty that is actually Art. 50(1), 50(3) or 50(4), and **≥ 1** sits in `compose/patterns.md`. | Falsifier for clause 1: exactly 178. Clause 2 falsifier: **< 20** — the KB scoped it correctly and only the summary prose was loose. Remedy is a **forward correction naming rows**, never an edit of a dated section (`172-P2`, `173-R4`). |
| `177-P5` | **A NOMINATION'S DENOMINATOR IS NOT A MEASUREMENT.** Of the three populations pass 176 set bars against — 780 absent slugs, 92 title-bare rows, 178 citations — **exactly one reproduces exactly** from committed artefacts. | Falsifier: **2 or 3** reproduce. (780 already confirmed at 780 pre-seal; the other two are `177-P3`/`177-P4` clause 1.) |
| `177-P6` | The instrument breaks **≥ 1 further time** beyond `177-D1` this pass, and **the KB is right wherever it accuses** — a **21st** consecutive pass. | Falsifier: zero further breaks, or an upheld accusation against a published cell. |
| `177-P7` | **≥ 5** new agents/repos verified **by reading the licence file** (not the badge), each checked for novelty against all eight content files first. | Falsifier: < 5 real new rows. **Padding is not permitted** — fewer real rows beat filler. |
| `177-P8` | **LATAM is not thinnest on every axis** — a **17th** pass, scored **per axis**, with the probed denominator printed for every gap (`172-D2`). | Falsifier: LATAM last on every axis measured. |
| `177-P9` | `eur-lex.europa.eu` remains unreachable from this session — a **42nd** pass — and the refusal is attributed to the **host/network**, with its own message printed, never to the method (`171-R1`, `165-R14`). | Falsifier: EUR-Lex answers. |

## Declined in advance

- **`152-R0` stands, a TWENTY-SIXTH pass.** An unattended pass may **BUILD** and may **not PUBLISH
  outward**. Nothing will be filed, mailed, or reported to any maintainer, regulator, standards body
  or directory, whatever this pass finds. Left for a human.
- **`gmilano/media-kb` still ships no licence file** — a ninth pass. Noted, not fixed: adding one is
  an owner's decision, not an unattended agent's.
