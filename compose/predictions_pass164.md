---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 164 — sealed predictions

> **Written BEFORE the first search of this pass.** Nothing below was written with knowledge of a
> single search result or a single byte of network output from this pass: the only commands run
> before sealing were `command -v` tooling probes, `grep`/`sort` over files already in the clone, and
> the one local extractor named in §5. Scored in `predictions_pass164_scored.md` at close. Pass
> number measured from the repository (`compose/predictions_pass163.md` is the newest and has a
> `_scored` twin, so 163 is CLOSED), **not** from `rotation.json` — whose `last_status` describes
> **healthcare pass c52** in Spanish with `pase cNN` / `## PNNN` / five regions, and which says in its
> own words that those conventions are not this KB's.

## Measured BEFORE sealing, and therefore NOT predictions

1. **Tooling.** `python3` (**3.13.18**, unchanged passes 157–164), `pdftotext`, `pandoc`, `xmllint`,
   `jq`, `unzip`, `gh` (**2.89.0**), `git`, `curl` are **PRESENT**. **`sqlite3` is MISSING — a seventh
   consecutive pass**; `in2csv` and `csvstat` likewise absent. All table arithmetic is Python's
   `csv`/`json`/`hashlib`.
2. **Local series maxima**, read from the FILES with numeric sort, never from `rotation.json`:
   `## Pattern 479`, `## P74`, `## Trend 717`, noise `#564`. This pass therefore opens at
   **Pattern 480**, **P75**, **Trend 718**, noise **`#565`**. The rotation field still says
   `media: 198` — now **366 ids behind the files** — and `noise_series_next` says 497, **67 behind**.
   The gaming rule applies a **seventh consecutive pass**: publish from
   `max(noise_series_next, local maximum READ IN THE FILES) + 1` = `max(497, 564) + 1` = **565**.
3. **The `#525` hole persists** and is again NOT repaired; renumbering would break every citation
   above it.
4. **Conventions, measured in code, not inherited:** English. The six non-trending content files
   (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`,
   `intel/market.md`, `compose/patterns.md`) **append at EOF**. `agents/trending.md` and
   `repos/trending.md` **prepend** a `## YYYY-MM-DD (pass NNN)` section after the intro block (**164
   dated sections standing in each**, oldest 2026-11-21). `intel/market.md` carries **four `###`
   regions** (North America, EMEA, APAC, LATAM — **no `### Global`**) under a per-pass
   `## Opportunities by region — pass NNN` anchor, plus a `## Pass NNN — cross-region reading`.
   Instruments live in `compose/code/pNNN-slug/`.
5. **The population is re-measured before any network call, because a nomination's claim about what
   is on disk is on this KB's own unusable-token list (`158-P0`, already reproduced twice).**
   `compose/code/p164-claim-census/repo_rows.json`, built fence-aware (a `|` inside a fenced block is
   not a row — `163-R9`'s lesson), over the eight content files:

   | quantity | measured |
   |---|---|
   | total table rows | **17,434** |
   | rows carrying a `github.com` repo | **8,508** |
   | distinct repo slugs (case-folded) | **4,017** |
   | **slugs appearing in more than one row** | **2,421** |

   🔴 **Nomination 1's "all 8,882 catalogue rows" is wrong three ways and this is its THIRD
   consecutive reproduction of `158-P0`:** the total is 17,434, the repo-bearing subset is 8,508, and
   neither is 8,882. **More important, neither is the right denominator.** A repo can only contradict
   *itself* if this KB names it **twice**, so the population under test is **2,421 slugs**, not 8,508
   rows — 72 % of the rows the nomination proposed to sweep cannot produce a finding by construction.

## Predictions

### Nomination 1 — the full claim census (🥇🥇🥇)

**`164-P1`** — A claim census over all **2,421 multi-row slugs**, reading **every** licence-naming
cell in every row (`163-R6`), finds **more than 10** repos carrying a live permissive cell that a
later row of this KB contradicts. **Falsifier: ≤ 10**, which makes pass 163's four a tail, not a class.

**`164-P2`** — 🔴 **The instrument will break in the hand, an EIGHTH consecutive pass.** Specifically:
a conflict detector run **without** the negation list the nomination made mandatory will produce
**more false positives than true positives** — because this KB's prose routinely quotes a wrong
licence in order to correct it (*"published elsewhere as MIT"*, *"MIT grant verb ABSENT"*,
*"MIT-ish … are wrong"*, *"documented MIT carve-out"*). Falsifier: FP ≤ TP on the naive run.

**`164-P3`** — 🔴 **`163-R6`'s own prescription is not implementable as written.** It says resolve the
**COLUMN**, by header. Prediction: the licence column is spelled **more than 8 different ways** across
the eight files, and **more than 20 %** of repo-bearing rows sit under **no resolvable header at all**
(rows inside prose, correction rows, and rows whose table header names no licence column). So
"resolve the column" cannot be the universal rule either, and the real rule must be positional-plus-
semantic. Falsifier: ≤ 8 spellings **and** ≤ 20 % headerless.

**`164-P4`** — The four repos pass 163 repaired in place (`AiSOC`, `mixpost`, `lights-pi`,
`meilisearch`) are **still correct** in the live files at the start of this pass, i.e. the repair
committed and was not reverted by a later append. Falsifier: any of the four reads unqualified
permissive again.

### Nomination 2 — closing `163-G2`, the Cetic sector table (🥇🥇)

**`164-P5`** — `search/code` for the **ISBN 978-65-6165-026-7**, or for `H10` together with
`TIC Empresas`, reaches a mirror carrying the **per-sector** AI-adoption figures, and the
**information-and-communication sector exceeds the 17 % national figure**. **Falsifier: no mirror
carries sector values** — in which case LATAM's sector reading stays qualitative and is labelled so.
Mandatory and pre-committed: `-repo:gmilano/media-kb` on every probe (`163-R10`), classification by
**PATH not hit count**, and probing in **PORTUGUESE** — the Spanish channel returned Spain twice.

**`164-P6`** — 🔴 The probe will be **captured**: `H10` alone is a chemistry/airframe/vitamin token and
will return > 90 % irrelevant hits. Falsifier: `H10` alone returns majority-relevant hits.

### Nomination 3 — the North American primary over the mirror channel (🥇)

**`164-P7`** — **BTOS's NAICS 51 value is reachable over `raw` in at least one repository, and it
disagrees with the 48.7 % this KB publishes by more than 1 point** — because BTOS is biweekly and the
published figure carries no reference period. **Falsifier: within 1 point, or unreachable.**

### Regional — all four, stated so that silence cannot pass for coverage

**`164-P8`** — **LATAM will again not be the thinnest region.** Three consecutive passes have
predicted LATAM thinnest and found it otherwise (161, 162, 163). Prediction: LATAM yields **at least
one primary-grade figure** this pass. Falsifier: zero.

**`164-P9`** — **APAC yields the most REGULATORY material and the fewest permissive repos**; **EMEA
yields the best statistical level**; **North America yields the most code**. Scored per limb, 3 limbs.

### Channel and hygiene

**`164-P10`** — `curl -sI` is **still host-split** (`163-R8`): it answers **200/404 on
`raw.githubusercontent.com`** and **403 on `github.com`**. Falsifier: either host inverts.

**`164-P11`** — `gh api repos/{owner}/{repo}` is **refused** for out-of-scope repos while
`search/repositories`, `search/code` and `raw` **serve the same repositories** (`161-R2`, thirteenth).

**`164-P12`** — Link rot across the slugs probed this pass is **under 1 %**, with a real/invented
control pair run in the same batch. Falsifier: ≥ 1 %, or no control arm.

**`164-P13`** — A secondary roundup's stars or licence is **unusable a NINETEENTH time**: at least one
roundup read this pass misstates a star count by **> 20 %** or a licence outright.

**`164-P14`** — 🔴 **Nothing is reported outward a THIRTEENTH pass.** `152-R0` stands: an unattended
pass may BUILD and may not PUBLISH outward. Any defect this pass finds in a third party's data is
**left for a human**. This is a commitment, not a forecast, and it is sealed so that its breach would
be visible.
