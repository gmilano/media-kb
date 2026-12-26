---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 172 — predictions, sealed before the first search

> **Plane: the UNTERMINATED-CLAIM plane.** Pass 171 deleted three file-level as-of sentences and
> `make asof` went from 3 accusations to 0 — this KB's first rule measured to move its own output.
> But the gate still prints **4,401 of 7,789 attributed rows (56.5 %) postdate the nearest claim
> above them** and declines to accuse, and nomination 2 reads that figure as evidence that the
> remaining **47 historical section claims** are a *habit* rather than three stale sentences.
>
> Reading the gate's own code before sealing says the figure may not mean that at all.
> `asof_audit.py` attributes each data row to its **nearest preceding as-of header** — and nothing
> else. There is no section boundary in the attribution. A claim written inside the pass-30 section
> of `agents/top.md` therefore owns every data row until the *next as-of header*, which may be
> thousands of rows and dozens of passes later. **In an append-only KB, a dated claim with no
> terminator is a claim about everything written after it, forever.** That is a different defect
> from the one nomination 2 names, it has a different remedy, and the two are distinguishable with
> zero network calls. This pass tries to tell them apart.
>
> **Order of operations, fourth consecutive pass (procedure, not event):**
> `add_repo access:"push"` → `make hooks` → `make gate` → `make asof` → **this seal commit** → first search.
> Measured before sealing: `make hooks` reports SOURCE/INSTALLED/EXECUTABLE on
> `compose/code/p170-symmetric-grant/pre-commit` (1,981 B); `make gate` exits 0 at
> **DEFECTS: 0 / ACCUSATIONS: 0** over 4,151 repos and 5,138 rows against the committed oracle
> (2,888 repos, 285 withheld as NEEDS-TEXT, 76 CC-ABSTAIN, 3 WAIVED); `make asof` exits 0 at
> **AS-OF ACCUSATIONS: 0**, 52 claims found, 0 file-level, 47 historical.
>
> Noise series: `rotation.json`'s `media` field reads **198** on open and `noise_series_next` reads
> **497**; the maximum noise id actually present in these files is **`#650`** (Trend 803). Pass 172
> publishes from **`max(198, 497, 650) + 1 = #651`**, never from the field — gaming's rule, and an
> **eighth** consecutive pass of stale counters it protects against. Unit counters read from the
> files, not from memory: Trend **803** → 804, Pattern **500** → 501, pass dir
> `p172-unterminated-claim/`.

| id | claim | falsifier |
|---|---|---|
| `172-P1` | **Nomination 2, its letter, and I seal it AGAINST the nomination.** Promoting the 47 historical section claims to accusations *under section-bounded attribution* finds **fewer than 5** that were already false on the day their own section was written. The 56.5 % is produced by the **attribution window**, not by the claims: `asof_audit.py` ends a claim's span at the next as-of header and never at the end of its own section | **≥ 5 of 47** genuinely false within their own section bounds — nomination 2 is right, the defect predates the file-level headers, and the remedy is an annotation beside each |
| `172-P2` | *(mine, the pass's own axis)* **A dated claim in an append-only file has no TERMINATOR, and that is the schema defect — not the date.** Claim: **≥ 1 of the 47 claims owns > 1,000 data rows written > 20 days after it**, and the single widest span owns **more rows than the three file-level headers pass 171 deleted did**. If so the remedy is a scope terminator (`<!-- as-of-scope: ends at pass N -->` or an explicit row count), not a column and not 47 annotations | every claim's span closes within its own section, which would make the 56.5 % a true statement about the claims and hand the plane straight back to nomination 2 |
| `172-P3` | **Nomination 3: all three of `axiomatic-systems/Bento4`, `pimcore/pimcore` and `resourcespace/resourcespace` carry a grant the 16-spelling × 3-branch reader could not see, and ≥ 1 carries it in a PACKAGING MANIFEST rather than in any file named `LICENSE*`** — `170-R9`'s class, reproduced on a corpus chosen before it was known | any of the three is genuinely ungranted, which is the bigger finding and must be published as one |
| `172-P4` | **Nomination 1: a 과학기술정보통신부 고시 or 지침 issued under 인공지능 기본법 시행령 제23조 is reachable in `search/code`, and it changes the scope of ¶④ in at least one direction.** Mandatory, from the nomination: probe by 고시 number and by `시행령 제23조`, **never** by `워터마크` (`171-R10`: 0 in the Act and 0 in the Decree) | no instrument found — `Pattern 499` step 1 then stands on the Decree alone and must say so where a studio reads it |
| `172-P5` | **Nomination 4 is PAID IN PART, and the part is named before it is run.** The 746-owner platform sweep is declined a fourth time; instead both axes are measured on the **319-owner localisation corpus already committed** (`p167-ownership/population.json`, 965 repos with `stars` + `owner`; `locations.json`, the placed/unplaced partition) — **stars with zero network calls**, age from ~10 `search/repositories` pages. Prediction unchanged from pass 169: **stars and age are also null, < 10 % difference in medians**, making `168-R9` total on four axes | ≥ 10 % median difference on either axis — the unplaced owners are a *different population*, and `168-R9` is false |
| `172-P6` | **The budget trade is stated, not implied** (nomination 4's own demand): the axis this pass drops to pay it is the **second 50 citations** of nomination 3 — `172-P3` reads the 3 named repos and does **not** extend to citations 51–100 | the trade is left implicit, or both are claimed and one is padded |
| `172-P7` | **My instrument breaks ≥ once, and wherever it accuses this KB the KB is right — a SIXTEENTH consecutive pass** | the instrument is clean, or an accusation against the KB is upheld |
| `172-P8` | **LATAM is not the thinnest region, a TWELFTH consecutive pass** — and per `167`'s correction, thinnest is said **per axis**, never as a global word | LATAM thinnest on every axis measured |
| `172-P9` | **A secondary roundup is wrong about licence, stars or last-push again** — it has been at least one of the three for every pass this KB has checked | every roundup claim checked is correct on every column |
| `172-P10` | **Link rot < 1 %** across every repository this pass cites, measured by `git ls-remote` with a real/invented control pair **printed**; and per `171-R1`, `curl -sI` is used **only** against `raw.githubusercontent.com`, where it was measured to discriminate 200 from 404, and **never** against `github.com`, where it fails closed at 403 for real and invented alike | ≥ 1 % rot, no printed control pair, or `curl -sI` used as a verifier against `github.com` |
| `172-P11` | **Every region that returns nothing is written down as an informed gap, by name, with the query that found nothing** — `Japan`, `Brazil`, `Argentina`, `Colombia` are the standing four | a region returns nothing and the file is silent about it |
| `172-P12` | **Nothing reported outward — a TWENTY-FIRST pass under `152-R0`.** An unattended pass may BUILD and may not PUBLISH outward | anything is filed, mailed or reported |

## What would make this pass worth reading

`172-P1` is sealed **against the nomination that produced this pass**, which is the only honest way
to run it. Nomination 2 read 56.5 % as a confession. Reading the gate's source says the same number
is also exactly what you get from an attribution rule that never closes a span. Both readings
predict the number; only one predicts *which rows*. Section-bounded attribution separates them in a
single run with no network call, and whichever way it falls the KB learns something it cannot
currently state: either it has a 47-instance habit, or it has one rule whose window is wrong and a
number that has been read as evidence for four passes.

`172-P2` is the part nomination 2 did not ask for, and it is the part with a cheap remedy. If a
claim's span runs past its own section, then **no amount of re-dating fixes it** — a true date with
an unbounded scope is still false about the rows it reaches. Pass 171 fixed three sentences by
deleting them. 47 sentences cannot be deleted, because `171-R2`'s own rule says rewriting a dated
section is rewriting history. A terminator is the only remedy that is compatible with both.

`172-P5` is the fourth answer to a three-times-declined nomination, and it is deliberately **not**
the sweep the nomination asked for. The nomination's own words — "a pass that cannot run it should
say which of its own four axes it would drop to pay for it" — make a partial payment with a named
scope difference legitimate and a silent fourth decline not. The scope difference is real and is
stated here before the measurement: the 746 are **platform** owners, the 319 are **localisation**
owners, and a null result on the second is evidence about `168-R9` without being proof about the
first. If it comes out non-null, the nomination was right to keep asking and the expensive sweep is
warranted for pass 173.

## What this pass is NOT doing, and why

- **The 746-owner platform sweep** (`172-P5`, `172-P6`): declined a fourth time, budget stated.
- **Citations 51–100 re-read** (nomination 3's extension): dropped, and named as the trade.
- **`워터마크` as a probe** anywhere (`171-R10`): it is a captor for this plane, measured at 0 in
  both Korean instruments.
- **`"MAM"` as a probe** (`171-R6`): 0 of 8, all substrings of *mamba/mame/mammoth/mam_mol*.
- **`curl -sI` against `github.com`** (`171-R1`): fails closed at 403 for real and invented alike.
- **Reporting anything outward** (`152-R0`, twenty-first pass).
