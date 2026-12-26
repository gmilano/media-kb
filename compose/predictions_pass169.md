---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 169 — predictions, sealed before the first search

> **Plane: the UNPLACED-COMPOSITION plane.** Pass 168 measured that **63.9 %** of platform-layer
> owners (477 of 746) and **62.7 %** of agent-layer owners (200 of 319) are `UNPLACED-BY-PROBE`, and
> `168-R9` read that figure as a property of the **channel** rather than of the projects. Nomination 2
> asks what the unplaced share is *made of*. This pass answers it from data already on disk — no new
> sweep, per the nomination's own mandatory clause and `165-R9`.
>
> **Order of operations this pass, and it is itself a sealed claim (nomination 4):**
> `add_repo access:"push"` → `make hooks` → **this seal commit** → push → first search.
> Pass 168's push succeeded because `add_repo` preceded the clone; **the lesson was the ORDER**, and
> the order is reproduced deliberately here.
>
> Noise series: `rotation.json`'s `media` field reads **198** on open; the maximum noise id actually
> present in these files is **`#623`** (Trend 776). Pass 169 publishes from **`max(198, 623) + 1 =
> `#624`**, never from the field — gaming's rule, and the fifth consecutive pass of stale counters it
> protects against.

| id | claim | falsifier |
|---|---|---|
| `169-P1` | **Nomination 2's question is ALREADY ANSWERED by pass 168's own published table, by arithmetic, with zero new computation** — `cross_type_placement` gives `Organization 196/537` and `User 73/208`, from which the org share of the placed and of the unplaced both follow. A THIRD consecutive reproduction of `168-R2`: *a nomination is a memory, and what a pass remembers least reliably is what it did last.* | the two shares cannot be derived from the published table without a new probe |
| `169-P2` | **Nomination 2's letter HOLDS: placed and unplaced differ by < 10 points on `type:org` share**, confirming `168-R9` from a second direction — unplaceability is a channel property, not a project property | ≥ 10 points |
| `169-P3` | *(mine, the pass's one genuinely new axis)* **the unplaced are NOT uniform on an axis the probe never touched: owner FOOTPRINT in this KB.** Placed owners hold a **higher median row count** in `platform_owner_rows.json` than unplaced owners | equal or inverted medians — which would make the unplaced share uniform on every axis this KB can read, and `168-R9` total rather than partial |
| `169-P4` | **Nomination 3: wiring the `168-R3` Apache STRUCTURAL rule changes ZERO published rows**, because this KB reads titles before bytes and the title is present | ≥ 1 row changes |
| `169-P5` | **Nomination 4: the installer makes the hook fire on the FIRST commit of the pass** — which has not happened in any pass of this KB | the seal commit goes in with no gate output |
| `169-P6` | **Nomination 1 CANNOT be executed this pass and the honest reading is PENDING, not LAPSED.** LFCA transitory *cuarto* expires **no earlier than 2027-01-29**; today is **2026-12-26**, so the clock has **34 days** left. A probe now that finds no mirror is evidence of **nothing**. The nomination's own prediction is unfalsifiable until the date, and saying so is the finding | the reglamento is already published, or the clock is shown to have expired |
| `169-P7` | **A stem probe (`dobla`, per `168-R11`) still returns no reglamento mirror** — recorded as a dated NEGATIVE with its own expiry, not as a lapse | a mirror exists |
| `169-P8` | **My instrument breaks ≥ once, and wherever it accuses this KB the KB is right — a THIRTEENTH pass** | the instrument is clean, or an accusation is upheld |
| `169-P9` | **LATAM is not the thinnest region, a NINTH consecutive pass** | LATAM thinnest on every axis measured |
| `169-P10` | **A secondary roundup is wrong about licence or last-push again**, after pass 168 broke the licence streak at 22 and found `last push` wrong by 684 days instead | all roundup claims checked are correct on both columns |
| `169-P11` | **Link rot < 1 %** across every repository this pass cites, by `git ls-remote` with a real/invented control pair — never `curl -sI` (403 for everything through this proxy), never `github.com` as a liveness channel | ≥ 1 % rot, or no control pair run |
| `169-P12` | **Nothing reported outward — an EIGHTEENTH pass under `152-R0`.** An unattended pass may BUILD and may not PUBLISH outward | anything is filed, mailed or reported |

## What would make this pass worth reading

A pass that only confirmed `168-R9` would be a pass that spent an hour proving a negative twice.
**`169-P3` is the one claim here that pass 168's data cannot answer by arithmetic**, and it is the
only one whose refutation would change what this KB believes: if the unplaced are indistinguishable
from the placed on *footprint* as well as on *type*, then `UNPLACED-BY-PROBE` is pure channel noise
and every regional ownership figure in this KB is a sample of **36 %** of its population with no
measurable bias — which is a far stronger claim than the one pass 168 published, and is sellable as a
coverage statement rather than apologised for as a gap.
