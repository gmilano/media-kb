---
industry: media
region: Global
updated: 2026-12-25
---

# Pass 145 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single result from this pass. Scored in `predictions_pass145_scored.md` at close.
> Pass number measured from the repository (`predictions_pass144*` is the newest), not from
> `rotation.json`.

**Plane: EXECUTION #4 — the Annex E / AIGC label READER, against four containers.**
Inherited directly from pass 144's nomination 1. `Pattern 415` steps 1–3 are specified and **NOT
EXECUTED**: the seven keys are known, the five disagreeing shapes are measured, and no asset has ever
been written or read by this KB. Secondary planes, both cheap and both inherited: **`144-G1` (India,
the `synthetically generated information` regime)** and **`144-G2` (`suspension`)**.

**Channel declared before the numbers (`145-R1`, inheriting `143-R1` and `144-R1`):**
`repos/{owner}/{repo}` is scoped to this session's attached repositories and will **NOT** be used as
an existence check. Existence by `git ls-remote`. Stars/push by `search/repositories` with a `repo:`
qualifier. Licence **by bytes** from `raw.githubusercontent.com`, **every** spelling collected and
never the first (`Pattern 414`), both branches, classified by **grant verb** (`Pattern 412`) with
whitespace normalised before matching (healthcare `3052-R4`). Every `search/code` probe carries
`-repo:gmilano/media-kb` (healthcare `3052-R3`).

---

## P1 — 🥇🥇🥇 The reader costs under 200 lines, and at least one container needs a parser neither PIL nor ffmpeg supplies

A conformance reader covering all four shapes of `Pattern 415` step 4 — XMP in PNG `iTXt`, XMP in
JPEG `APP1`, an ISO-BMFF top-level `AIGC` box, and `ffmpeg -metadata` under Chinese-language keys —
costs **< 200 lines** of Python, and **≥ 1 of the four** cannot be reached through `PIL` or
`ffmpeg`/`ffprobe` and requires a hand-written container walker.

**Falsifier:** all four fall out of existing libraries with no hand-written parsing. If that happens
the interoperability problem on this plane is a pure *convention* problem, not a *tooling* problem,
and must be renamed as one in `intel/trends.md`.

**Sub-prediction P1a:** the box is the one that needs the hand-written walker, and the walker is
**under 60 lines**, because ISO-BMFF top-level boxes are a length+fourcc chain.
**Sub-prediction P1b:** `ffprobe -show_format` will **not** expose a top-level unknown box at all —
it reports *format-level tags*, which is a different thing from an unrecognised sibling of `moov`.

## P2 — 🥇🥇 India is findable only by its own vocabulary, and `SGI` is a captor

**≥ 1 repository** implements or at least names the Indian metadata duty, and it is findable **only**
by the rule's own words — `synthetically generated information` — and **not** by `AIGC`, `C2PA` or
`TC260`.

**Falsifier:** zero repositories under the rule's own vocabulary, in which case India is a true
greenfield and that is the finding and the opportunity, not a failure.

**Sub-prediction P2a (captor check, run FIRST):** the acronym **`SGI` is unusable** — it returns
Silicon Graphics / SGI Irix material and scientific-computing noise, with **< 10 %** of a top-20
sample about synthetic content.
**Sub-prediction P2b:** the spelled-out phrase returns a **small** count (**< 500**), which is the
signature of a real but young regime rather than of a captor.

## P3 — 🥇🥇 `suspension` costs 0 tables and 1 column, and makes four verdicts into five

Adding reversible `suspension` alongside irreversible `revocation` to `consent_revocation_vrev`
costs **0 new tables and exactly 1 new column**, and `Pattern 416`'s verdict set goes from four
(`VALID` / `REVOKED` / `TAMPERED` / `STALE`) to **five**.

**Falsifier:** it needs a table of its own, **or** the fifth verdict collapses semantically into
`VALID` and is therefore not a verdict.

## P4 — 🥇 The three-value `Label` domain is the standard's, and OneBox's fixed `"1"` is an application choice

`zerone-agents/agent-runtime` types `Label` as `"1" | "2" | "3"`; `wangzhishou/OneBox` fixes it to
`"1"`. **The typed three-value domain is the correct reading of the standard**, and the fixed value is
an application choice recoverable from a **third** implementation or a conformance fixture.

**Falsifier:** a third implementation also fixes `"1"`, or the standard's recoverable text admits only
one value — in which case `zerone`'s union type is the defect and this KB must say so.

## P5 — The remover is the acceptance test, and it fails closed

Round-tripping an asset through a writer built to `Pattern 415` and then through the documented
strip path makes the reader report **absent** — the stripper test **fails closed**. Written as a real
executable test this pass, not as a specified one.

**Falsifier:** the reader still reports the field present after stripping (the strip is partial, and
the 630-byte `iTXt` figure is one container's packet rather than the field), or the write path cannot
be reproduced well enough to strip.

## P6 — 🔴 At least one repository this pass cites disagrees with its own badge

Applying `Pattern 414` (**collect every licence filename, never the first**) to this pass's citation
set, **≥ 1 repository** reports a different licence by bytes than by API badge, or turns out
**dual-licensed** with one half unrecorded — repeating pass 144's `storytold/artcraft` correction.

**Falsifier:** zero disagreements across the whole cited set, which would be the **second**
consecutive clean pass and should be reported as evidence that the canonical-template hypothesis of
pass 144 is holding, not as a success of this KB's past data entry.

## P7 — Regional shape: India is the only region with a duty AND a clock; LATAM has none in force

Across North America, EMEA, APAC and LATAM, **India is the only jurisdiction** that pairs a
persistent-metadata duty with a **removal clock**, and **LATAM has no AI-labelling instrument in
force** — only bills.

**Falsifier:** a second clock anywhere (EU AI Act Article 50 transparency, a US state statute, a
Chinese measure), or any LATAM instrument actually in force.

## P8 — The standard's own text stays unread (`144-G6`), and the keys survive anyway

`openstd.samr.gov.cn` and `std.samr.gov.cn` are recorded **NO_DNS**. **Prediction: the seven keys are
re-confirmable from a third independent implementation without ever reaching the standard's text**,
and `144-G6` therefore carries to pass 146 **unclosed but de-risked**.

**Falsifier:** a third implementation disagrees about the key *names* (not their values or envelope),
which would make every row this KB has published on this plane provisional.

## P9 — `rotation.json`'s media counter reads stale for the FOURTEENTH consecutive pass

The field `noise_series_by_industry.media` reads **198** at seal time. The local maximum read out of
the content files is **`#330`** (pass 144, Trend 547) — **132 behind**. **Prediction: the field is
still 198 or anything below `#330` when this pass writes it**, confirming the settled policy *the
file is the RACE, the repository is the RECORD*. Publishing from `max(local) + 1 = #331`.
`noise_series_next` belongs to other runners and will **NOT** be touched — seventeenth consecutive
pass.

**Falsifier:** the field reads ≥ 330, meaning a corrector finally survived.

## P10 — The execution debt is the headline, whichever way it falls

`G66-7`-equivalent on this KB: passes 141–144 shipped a voucher, an evidence export, a revocation
list and a status service — **all against synthetic fixtures**. **Prediction: this pass is the first
to run its instrument against a REAL third-party artefact** (an asset written by, or stripped by,
code recovered from the census) rather than only against one it generated itself.

**Falsifier:** no third-party artefact is reachable and the round-trip is again fixture-only, in which
case the debt is **not** discharged and must be stated as the fifth consecutive fixture-only pass.

---

### Shelf, declared at seal (not predictions — debts carried in)

| Id | Debt | Passes carried |
|---|---|---|
| `144-G3` | No US state likeness statute beyond ELVIS reached; `Pattern 401` unsatisfied on this plane | 2 |
| `144-G4` | Japan contested — third pass needing a note | 3 |
| `144-G5` | POPIA s.11 unread | 2 |
| `144-G6` | `GB 45438-2025` own text unread (NO_DNS both hosts) | 2 |
| `142-G7` | `PL 2338/2023` text unread | 4 |
| `142-G9` | China enforcement counts single-channel | 4 |
| `141-G3` | No permissive production-planning platform — fifth pass unrefreshed | 5 |
| `G66-7` | Fleet: nothing deployed against a real system | 34 |

### Unusable tokens carried into this pass

`标识` alone (5,300,224 hits — only usable paired with `AIGC` or a `repo:` qualifier) · the **first**
licence filename as an identity signal · a shared GitHub **organisation** as a predictor of a sibling's
licence · `"GB 45438"` as a count · `revoke`/`revocation`/`withdraw` scoped to any repo with a login ·
`"revoked_at" + "consent"` · `"consent_revocation"` · licence **byte count** as identity ·
`content credentials` as a census query · `c2pa` sorted by stars (returns watermark **removers**) ·
`search/repositories` as an organisation census · `call sheet` · `extras` in Spanish ·
`production management film` · `background actor` · `supporting artist` · `voucher` · `avail` ·
`casting` · `crowd simulation` qualified · `awk IGNORECASE` under `mawk`.
**`curl -sI` and `WebFetch` remain RETIRED from this list as environment limits, not tokens.**
