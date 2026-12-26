---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 166 — sealed predictions

> **Written BEFORE the first search and before the first network call of this pass.** The only
> commands run before sealing were `command -v` tooling probes, `grep`/`sort`/`wc` over files already
> in the clone, and the local fence-aware census in §5 — which reads the working tree and touches no
> host. Scored in `predictions_pass166_scored.md` at close.
> Pass number measured from the repository (`compose/predictions_pass165.md` is the newest and has a
> `_scored` twin, so 165 is CLOSED), **not** from `rotation.json`, whose `last_status` describes
> **healthcare pass c52** in Spanish with `pase cNN` / `## PNNN` / five regions and says in its own
> words that those conventions are not this KB's.

## Measured BEFORE sealing, and therefore NOT predictions

1. **Tooling.** `python3` (**3.13.18**, unchanged passes 157–166), `pdftotext`, `jq` (**1.7**),
   `gh` (**2.89.0**), `git` (**2.43.0**), `curl` (**8.5.0**) are **PRESENT**.
   **`sqlite3` is MISSING — a NINTH consecutive pass.** All table arithmetic is Python's
   `csv`/`json`/`hashlib`.
2. **Local series maxima**, read from the FILES with numeric sort, never from `rotation.json`:
   `## Pattern 485`, `### P75`, `## Trend 743`, noise `#590`. This pass therefore opens at
   **Pattern 486**, **P76**, **Trend 744**, noise **`#591`**. The rotation field still says
   `media: 198` — now **392 ids behind the files** — and `noise_series_next` says 497, **93 behind**.
   The gaming rule applies a **ninth consecutive pass**: publish from
   `max(noise_series_next, local maximum READ IN THE FILES) + 1` = `max(497, 590) + 1` = **591**.
3. **The `#525` hole persists** and is again NOT repaired; renumbering would break every citation
   above it.
4. **Conventions, measured in code, not inherited:** English. The six non-trending content files
   (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`,
   `intel/market.md`, `compose/patterns.md`) **append at EOF**. `agents/trending.md` and
   `repos/trending.md` **prepend** a `## YYYY-MM-DD (pass NNN)` section after the intro block
   (**166 dated sections standing in each**, oldest 2026-11-21). `intel/market.md` carries **four
   `###` regions** (North America, EMEA, APAC, LATAM — **no `### Global`**) under a per-pass
   `## Opportunities by region — pass NNN` anchor, plus a `## Pass NNN — cross-region reading`.
   Instruments live in `compose/code/pNNN-slug/`.
5. **The population is re-measured before any network call** (`158-P0`), fence-aware, over the eight
   content files — `compose/code/p166-licence-time/census.py`:

   | quantity | measured, pass 166 | nomination 1 said | pass 165 measured |
   |---|---|---|---|
   | total table rows | **17,774** | — | 17,586 |
   | rows carrying a `github.com` repo | **8,768** | — | 8,707 |
   | **distinct repo slugs** (case-folded) | **4,135** | **4,121** | 4,121 |
   | slugs appearing in more than one row | **2,482** | — | 2,466 |
   | **multi-repo rows** (must be skipped, `164-R4`) | **105** | — | 105 |

   📌 **`158-P0`'s weak form reproduces for a SECOND consecutive pass.** Nomination 1 says "all
   **4,121** slugs" and was exactly right when pass 165 wrote it; it is **14 slugs stale** one pass
   later. Pass 165 recorded the same effect at 104 slugs. **The decay rate is not the finding — the
   finding is that it is never zero, so the denominator must be re-measured every pass and never
   quoted from the nomination that commissioned the sweep.**

## Predictions

### Nomination 1 — census the licence-TIME family by NAME (🥇🥇🥇)

**`166-P1`** — A sweep over all **4,135** distinct slugs for the *named* tokens
(`FSL-1.1-MIT`, `FSL-1.1-ALv2`, `FSL-1.0`, `BUSL-1.1`, `BUSL`, `Business Source License`,
`Functional Source License`, and the `Change Date` / `Change License` / `Additional Use Grant`
clause set) across **licence files AND manifests** finds **MORE THAN 8** repositories in this KB's
catalogue carrying a time-converting licence.
**Falsifier: ≤ 8**, which makes `charmbracelet/crush` a curiosity like `mcp-for-blender`.

**`166-P2`** — **MORE THAN HALF** of those repos are published by this KB with an **unqualified
permissive cell** or a bare `NOASSERTION`. **Falsifier: half or fewer.**
📌 Scored separately from `166-P1` on purpose: the nomination fused a population claim with a
defect-rate claim, and pass 165's `165-P1` was a SPLIT precisely because a fused prediction can be
right on its letter and wrong on its intent.

**`166-P3`** — 🔴 **The instrument will break in the hand, a TENTH consecutive pass.** Named in
advance so it cannot be claimed afterwards: **the dominant failure will be a FALSE POSITIVE from the
word `Change` or the word `Business`**, because `Change Date` is two ordinary English words and
`BUSL` collides with nothing while `Business Source License` appears in prose that *describes* the
licence without being it. I predict **more than a third** of raw token hits are not grants.
Falsifier: under a third.

**`166-P4`** — Of the time-converting repos found, **at least one is in `agents/top.md` Tier 1**, the
tier this KB heads *"safe to build on"* — the same defect shape as `mcp-for-blender` in pass 164.
Falsifier: none in Tier 1.

### Nomination 2 — RUN the gate as a gate, installed, before the commit (🥇🥇)

**`166-P5`** — Installed as `.git/hooks/pre-commit` and run against pass 166's **own output BEFORE**
its commit, the gate **blocks at least one row this pass was about to publish**.
**Falsifier: it passes first time**, which would mean appends really are safe and `164-R2`'s leak
was entirely historical.

**`166-P6`** — 🔴 **A prediction AGAINST the nomination, as pass 165 made a habit of.** The
nomination treats "the gate blocks a row" as success. I seal the stronger and less comfortable
claim: **if the gate fires at all, the FIRST thing it catches will be the gate's own false positive
and not a real defect** — because that is what happened on first run in pass 165 (5 of 7), and
because this pass is about to add a licence family (`FSL`, `BUSL`) that the gate's permissive
pattern has never seen. Falsifier: the first block is a genuine defect.

### Nomination 3 — close `165-G2`, EMEA by NACE DIVISION (🥇)

**`166-P7`** — A mirror reachable through `search/code` or WebSearch carries `isoc_eb_ai` (or its
published equivalent) at **NACE DIVISION** level rather than section level.
**Falsifier: no division-level mirror in the channel.**

**`166-P8`** — If reached, the division covering film/TV/radio (**J59–J60**) is **MORE THAN 15
POINTS BELOW** the section J figure of **70.7 %**. Falsifier: within 15 points.
**If `166-P7` is REFUTED, `165-G2` must be carried forward EXPLICITLY as still-open and EMEA's
70.7 % relabelled "section J, contains software publishers" wherever this KB prints it** — that
relabelling is then mandatory, not optional.

### Nomination 4 — fill `165-G1`, or prove the zero is real (🥇)

**`166-P9`** — Lowering the star floor to **10** and dropping the licence qualifier finds **MORE
THAN 20** dubbing/subtitling agent repos. Falsifier: ≤ 20, which makes the absence closer to
absolute than to a licence gap.

**`166-P10`** — Of those found, **FEWER THAN A THIRD are permissive** — i.e. `165-G1` is a
**licence** gap, not an **existence** gap. Falsifier: a third or more permissive.
📌 Again split from its population claim deliberately.

### The standing channel and region laws

**`166-P11`** — **LATAM is not the thinnest region**, a **SIXTH** consecutive pass, and supplies at
least one primary-grade in-force instrument. Falsifier: LATAM thinnest on both counts.

**`166-P12`** — The four regions again separate by **WHAT** they bind rather than by intensity.
Scored limb by limb, and the EMEA limb is scored **as measurement**, which is where pass 165's
`165-P9` lost a quarter of its score.

**`166-P13`** — `gh api repos/{owner}/{repo}` stays **refused** while `search/*` and
`raw.githubusercontent.com` serve — **`157-R3`, fifteenth**.

**`166-P14`** — **Link rot < 1 %** across every URL this pass publishes, measured with a
**real/invented control pair in the same batch** and with `-w '%{http_code}'`, never `-sI`
(`164-R11`, `165-R14`).

**`166-P15`** — At least one secondary roundup **misstates a star count by > 20 % or a licence
outright** — **a TWENTY-FIRST consecutive pass**. Scored limb by limb, because pass 165's stars arm
was REFUTED (worst miss 13.4 %) while its licence arm was a decisive HIT.

**`166-P16`** — **Nothing is reported outward**, a **FIFTEENTH** pass under `152-R0`: an unattended
pass may BUILD and may not PUBLISH outward. Findings are left for a human.

---

*Sealed before the first search. Scored honestly at close, including against myself —
`166-P6` is a prediction AGAINST this KB's own nomination, and `166-P3` is a prediction that my own
instrument will fail.*
