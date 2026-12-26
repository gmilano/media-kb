---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 165 — sealed predictions

> **Written BEFORE the first search and before the first network call of this pass.** The only
> commands run before sealing were `command -v` tooling probes, `grep`/`sort`/`wc` over files already
> in the clone, and the local fence-aware census named in §5 — which reads the working tree and
> touches no host. Scored in `predictions_pass165_scored.md` at close.
> Pass number measured from the repository (`compose/predictions_pass164.md` is the newest and has a
> `_scored` twin, so 164 is CLOSED), **not** from `rotation.json`, whose `last_status` describes
> **healthcare pass c52** in Spanish with `pase cNN` / `## PNNN` / five regions and says in its own
> words that those conventions are not this KB's.

## Measured BEFORE sealing, and therefore NOT predictions

1. **Tooling.** `python3` (**3.13.18**, unchanged passes 157–165), `pdftotext`, `pandoc`, `xmllint`,
   `jq`, `unzip`, `gh` (**2.89.0**), `git`, `curl` are **PRESENT**. **`sqlite3` is MISSING — an eighth
   consecutive pass.** All table arithmetic is Python's `csv`/`json`/`hashlib`.
2. **Local series maxima**, read from the FILES with numeric sort, never from `rotation.json`:
   `## Pattern 483`, `## P74`, `## Trend 729`, noise `#576`. This pass therefore opens at
   **Pattern 484**, **P75**, **Trend 730**, noise **`#577`**. The rotation field still says
   `media: 198` — now **378 ids behind the files** — and `noise_series_next` says 497, **79 behind**.
   The gaming rule applies an **eighth consecutive pass**: publish from
   `max(noise_series_next, local maximum READ IN THE FILES) + 1` = `max(497, 576) + 1` = **577**.
3. **The `#525` hole persists** and is again NOT repaired; renumbering would break every citation
   above it.
4. **Conventions, measured in code, not inherited:** English. The six non-trending content files
   (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`,
   `intel/market.md`, `compose/patterns.md`) **append at EOF**. `agents/trending.md` and
   `repos/trending.md` **prepend** a `## YYYY-MM-DD (pass NNN)` section after the intro block
   (**165 dated sections standing in each**, oldest 2026-11-21). `intel/market.md` carries **four
   `###` regions** (North America, EMEA, APAC, LATAM — **no `### Global`**) under a per-pass
   `## Opportunities by region — pass NNN` anchor, plus a `## Pass NNN — cross-region reading`.
   Instruments live in `compose/code/pNNN-slug/`.
5. **The population is re-measured before any network call** (`158-P0`), fence-aware, over the eight
   content files — `compose/code/p165-manifest-gate/census.py`:

   | quantity | measured, pass 165 | nomination 1 said | pass 164 measured |
   |---|---|---|---|
   | total table rows | **17,586** | — | 17,434 |
   | rows carrying a `github.com` repo | **8,707** | — | 8,508 |
   | **distinct repo slugs** (case-folded) | **4,121** | **4,017** | 4,017 |
   | slugs appearing in more than one row | **2,466** | — | 2,421 |
   | **multi-repo rows** (must be skipped, `164-R4`) | **105** | — | 103 |

   📌 **Nomination 1's 4,017 is not an error — it is a MEASUREMENT WITH AN EXPIRY DATE.** It was
   exactly right when pass 164 wrote it and is **104 slugs stale one pass later**, because pass 164
   appended rows after measuring. This is the *weak* form of `158-P0`: not a false claim about disk,
   but a true one that decays. **A denominator inherited across a pass boundary is stale by
   construction in an append-only KB.** Re-measured here, and that is the only reason the sweep
   population is right.

## Predictions

### Nomination 1 — the per-repo, all-files, manifest-reading licence sweep (🥇🥇🥇)

**`165-P1`** — A sweep over all **4,121** distinct slugs that reads **every** licence-file spelling
*and* the **manifest** (`pyproject.toml`, `package.json`, `Cargo.toml`) finds **MORE THAN 3** further
repositories whose manifest-declared licence disagrees with their licence file(s).
**Falsifier: ≤ 3**, which would make `mcp-for-blender` the tail pass 163 thought it had ruled out.

**`165-P2`** — 🔴 **The instrument will break in the hand, a NINTH consecutive pass.** Named in
advance so it cannot be claimed afterwards: **the manifest `license` field has at least three
mutually incompatible SHAPES in the ecosystems swept** — a bare SPDX string, a table/object
(`{file = "LICENSE"}` or `{text = "..."}`), and a deprecated classifier list
(`License :: OSI Approved :: MIT License`) — and a reader that assumes the string shape will
mis-read or silently skip **more than 5 %** of the manifests it retrieves.
Falsifier: one shape covers ≥ 95 % of retrieved manifests.

**`165-P3`** — **`raw.githubusercontent.com` serves `HEAD` as a ref**, removing the `main`/`master`
guess that doubles every sweep this KB has ever run. Falsifier: `HEAD` 404s on a repo that `main`
serves. *(If HIT this is a channel finding worth more than the sweep: it halves the cost of every
future licence census.)*

### Nomination 2 — gate the repair rather than perform it (🥇🥇)

**`165-P4`** — Run as a gate over the **post-164** tree, classifying by **licence-DOMINANT cell** and
**skipping the 105 multi-repo rows**, the census returns **ZERO** live contradicted repos.
**Falsifier: non-zero**, which means pass 164's repair was itself incomplete — and note that pass 164
repaired by *repo* in principle but executed row by row, so this is a real test, not a formality.

**`165-P5`** — 🔴 **I predict against the nomination on its second limb.** The nomination expects zero
*now* and new defects *within two passes*. I seal the stronger claim: **the gate, run over a tree that
pass 164 declared repaired, finds at least one defect class the repair did not cover** — because
`164-R2` was stated as a rule about repos but implemented as a search over the four repos already
known. Falsifier: the only defects found are the four repos pass 164 already named.

### Nomination 3 — close `164-G1`, the BTOS **sector** file (🥇)

**`165-P6`** — `search/code` for `btos` plus a NAICS/sector token reaches a mirror carrying
**per-sector** values. Falsifier: no sector mirror exists in the channel.

**`165-P7`** — If reached, the Information-sector value **disagrees with the 48.7 %** this KB
publishes **by more than 2 points** — 48.7 % carries neither a cycle number nor a wording vintage, and
the series it would belong to began at 17.3 %. **Falsifier: within 2 points.**
**If `165-P6` is REFUTED, 48.7 % must be relabelled *"unverified, pre-202524 wording unknown"* wherever
this KB prints it** — that relabelling is then mandatory, not optional.

### The standing channel and region laws

**`165-P8`** — **LATAM is not the thinnest region**, a **FIFTH** consecutive pass, and supplies at
least one primary-grade in-force instrument. Falsifier: LATAM thinnest on both counts.

**`165-P9`** — The four regions again separate by **WHAT** they bind rather than by intensity:
APAC the most *new* instruments, EMEA the best *measurement*, North America the most *code*, LATAM the
most *binding corporate form*. Scored limb by limb.

**`165-P10`** — `gh api repos/{owner}/{repo}` stays **refused** while `search/*` and
`raw.githubusercontent.com` serve — **`157-R3`, fourteenth**.

**`165-P11`** — **Link rot < 1 %** across every URL this pass publishes, measured with a
**real/invented control pair in the same batch** and with `-w '%{http_code}'`, never `-sI`
(`164-R11`).

**`165-P12`** — At least one secondary roundup **misstates a star count by > 20 % or a licence
outright** — **a TWENTIETH consecutive pass**.

**`165-P13`** — **Nothing is reported outward**, a **FOURTEENTH** pass under `152-R0`: an unattended
pass may BUILD and may not PUBLISH outward. Findings are left for a human.

---

*Sealed before the first search. Scored honestly at close, including against myself —
`165-P5` is a prediction AGAINST this KB's own nomination, and `165-P2` is a prediction that my own
instrument will fail.*
