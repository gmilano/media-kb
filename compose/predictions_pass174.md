---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 174 — predictions, sealed before the first search

> **Plane: the ABSENT-EXEMPLAR plane.** Pass 173 found `swax/dub-anything` — a 1,260 B `LICENSE`
> that opens MIT and carries a **second grant below a `---` rule** placing one patch file under
> AGPL-3.0 — and nominated a sweep of **"every licence file in the committed oracle (2,888
> repositories)"**, stating the budget as **"Cheap: the licence bytes are already fetched; this is a
> re-read, not a re-fetch."**
>
> **Read before sealing, and both halves of that budget are wrong.** The oracle is
> `compose/code/p167-ownership/multi_hits.tsv`: **3,614 lines, and `awk -F'\t' '{print NF}'` returns
> 4 on 3,588 of them and 6 on 26.** The four columns are **slug, spelling, BYTES, TITLE LINE**. The
> body was never committed, so a ≥ 2-grant-family sweep is a **re-FETCH of 2,888 files**, not a
> re-read. And `grep -ic dub-anything multi_hits.tsv` returns **0** while the same slug appears in
> **4 catalogue rows** — **the sweep's population does not contain the sweep's own exemplar.**
>
> So this pass does not run nomination 1 as written. It runs the detector that actually found
> `dub-anything` in the first place: **`148-R3`'s byte formula used as a SCREEN.** A file titled
> `MIT License` at 1,260 B is 203 B more than a 4-byte holder can explain; the same arithmetic over
> the committed oracle costs **zero fetches** and selects **34 of 1,353** MIT-titled rows at
> ≥ 1,200 B. **That is the own axis, sealed against the nomination that produced the pass — a FOURTH
> consecutive pass to do so.**
>
> **Order of operations, sixth consecutive pass (procedure, not event):**
> `add_repo access:"push"` → `make hooks` → `make gate` → `make asof` → `make scope` → `make term`
> → **this seal commit** → first search. Measured before sealing, on a fresh full non-shallow clone:
> `make hooks` reports SOURCE/INSTALLED/EXECUTABLE on `p170-symmetric-grant/pre-commit` (1,981 B);
> `make gate` exits 0 at **DEFECTS: 0 / ACCUSATIONS: 0** over 4,167 single-repo rows and 5,152 rows
> (oracle 2,888 repos, 285 withheld NEEDS-TEXT, 76 CC-ABSTAIN, 3 WAIVED, 1 unaligned);
> `make asof` exits 0 at **AS-OF ACCUSATIONS: 0**, 52 claims, 0 file-level, 48 historical,
> **4,420 of 7,839 rows (56.4 %) postdating**; `make scope` reports **40 of 52 claims overreaching**,
> in-section **650 rows / 1 postdating**, creation-oracle **0**, widest span 1,042;
> `make term` prints baseline **3,869**, section-bounded **1**, marker-bounded **3,857**, both **1**
> — **the `## ` heading buys 3,868 rows (100.0 %), the markers buy 0.**
>
> **Noise series.** `rotation.json` carries `media: 198` and `noise_series_next: 497`; the maximum
> actually published in these files is **`#671`** (`Trend 824`). Per gaming's measured rule, this
> pass publishes from **max(field, local maximum READ IN THE FILES) + 1 = `#672`**, never from the
> field alone.

## The twelve

| id | claim | falsifier |
|---|---|---|
| `174-P1` | 🥇🥇🥇 *(own axis, sealed against nomination 1's method)* Fetching **only** the 34 MIT-titled oracle rows at ≥ 1,200 B finds **≥ 3 composite licence files** — two distinct grant families in one file — and **≥ 1 crossing from permissive to copyleft**, i.e. ≥ 1 row this KB publishes as permissive for a repository that also carries a copyleft obligation. | < 3 composites, which makes `dub-anything` a curiosity and the byte screen a dead instrument. Then say what the screen cannot see: a grant in `NOTICE`, in `README`, in a packaging manifest (`170-R9`), or inside the **1,314** files that sit *inside* the canonical band. |
| `174-P2` | 🥇🥇 The **145** Apache-titled oracle rows outside the 11,000–12,200 B band are **not** the same class: on a read of the 20 largest, **< 20 %** carry a second grant that **BINDS A NAMED PATH**; the rest are third-party **NOTICE appendices**, which `165-R12` already says are not grants. | ≥ 20 % bind a path — then the composite class is an order of magnitude larger than MIT alone and the headline belongs to Apache, not to MIT. |
| `174-P3` | 🥇🥇🥇 Nomination 2: replacing the attribution loop in `asof_audit.py` with the section-bounded one **and** applying `171-D2`'s quoted-claim fix in **BOTH** loops makes `make asof` print **1** postdating row of **650** attributed, and **all five** gates still exit clean on the same commit. | Any gate changes verdict — which would mean the bound moves something other than the number it was built for. **Mandatory, `171-R2`: the historical figures are NOT deleted.** Passes 171/172/173 keep their text and gain an annotation. |
| `174-P4` | 🥇🥇 Nomination 3: of the **22** repositories that returned no grant at 12 spellings on **either** branch (measured here: `$3=="NONE" && $4=="NONE"` on `branch_vs_head.tsv` — the sentinel is `NONE`, not the `NO-GRANT-FILE` the nomination implies), a probe of `docs/`, `Documents/`, `legal/`, `licenses/`, `LICENSES/` and the packaging manifests finds **≥ 5** grants, and **≥ 1** is a repository this KB currently publishes as ungranted. | < 5, which makes the 22 genuinely ungranted and is itself a publishable number. **Mandatory, `167-R7`: a REUSE `LICENSES/` shelf is not a grant and is counted separately.** |
| `174-P5` | 🥇🥇 Nomination 4: across the **147** non-standard trunks, repositories whose trunk asserts a **STATE** (`deprecated`, `announcement`, `bug*`, `old*`, an agent branch) have a median last-push **≥ 180 days** older than those whose trunk is a version or a release line. | < 180 days — the trunk name is decoration and `Pattern 503` must say so. ⚠️ `173-P5`'s refusal stands: `gh api repos/⟨slug⟩` is not a channel, so dates come from `search/repositories` with a printed control pair. |
| `174-P6` | 🥇🥇 *(own axis)* The oracle is **stale by COVERAGE, not wrong by CLASSIFICATION**: ≥ **1,000** of the 4,289 distinct catalogued slugs are **absent** from `multi_hits.tsv` — so `dub-anything`'s absence is a class and not an accident, and `ACCUSATIONS: 0` is in part a statement about what the gate was never shown. | < 1,000 absent, which would make the oracle broadly current and the exemplar's absence a one-off worth explaining on its own. |
| `174-P7` | My instrument breaks **≥ once** and the KB is right wherever it accuses it — an **EIGHTEENTH** consecutive pass. | zero breaks, or a break where the KB turns out to be wrong. |
| `174-P8` | **LATAM is not the thinnest region**, a **FOURTEENTH** consecutive pass, said **per axis**. | LATAM last on every axis measured. |
| `174-P9` | A roundup, directory or "best of" list is wrong about **licence, stars or last push** again. | every cited list checks out. |
| `174-P10` | Link rot **< 1 %** on the rows this pass touches, with a **printed** control pair, and `curl -sI` used **only** against `raw.githubusercontent.com` (`curl -sI` against `github.com` remains 403 here). | ≥ 1 %, or a control asserted rather than printed (`168-R1`). |
| `174-P11` | **Every empty region is written down by name with the query that found nothing** (`172-D2`: never "not placed" without the probed denominator). | a region left silent. |
| `174-P12` | **Nothing is reported outward** — a **TWENTY-THIRD** pass under `152-R0`. An unattended pass may BUILD and may not PUBLISH outward. | anything filed, mailed, or sent to a maintainer or directory. |

**Sealed in its own commit before the first search.** The four local measurements quoted above
(`NF`=4, the `0` for `dub-anything`, the 34-row screen, the 22-row both-`NONE` set) were taken
before this seal and are stated as measurements, not predictions; the twelve rows are what remains
open.
