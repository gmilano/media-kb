---
industry: media
region: Global
updated: 2026-12-25
---

# Pass 146 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single result from this pass. Scored in `predictions_pass146_scored.md` at close.
> Pass number measured from the repository (`predictions_pass145*` is the newest), not from
> `rotation.json`.

**Plane: EXECUTION #5 — READ AN ASSET THIS KB DID NOT WRITE (`145-G4`, and the real `G66-7`).**
Inherited directly from pass 145's nomination 1. The Annex E reader exists and is 189 lines; every
fixture it has ever read was written by this KB, so *correct* currently means *self-consistent*.
Secondary planes, all inherited and all cheap: **nomination 2 (what `clipforge` and `beacon`
actually produce)**, **nomination 3 (`145-R2` rider audit of this KB's OWN cited rows)**, and
**nomination 4 (`145-G2`, the Indian gazette as a mirror)**.

**Channel declared before the numbers (`146-R1`, inheriting `143-R1`, `144-R1`, `145-R1`):**
`repos/{owner}/{repo}` is scoped to this session's attached repositories and will **NOT** be used as
an existence check. Existence by `git ls-remote` — and, per `145-R3`, **`ls-remote` is an existence
test and not an identity test**: any row whose owner/name could have been renamed is re-checked by
reading the licence bytes at the *cited* path. Stars/push by `search/repositories` with a `repo:`
qualifier. Licence **by bytes** from `raw.githubusercontent.com`, **every** spelling collected and
never the first (`Pattern 414`), both branches, classified by **grant verb** (`Pattern 412`) with
whitespace normalised before matching (healthcare `3052-R4`) — and, per `145-R2`, **the grant verb is
necessary and not sufficient**: every citation is also screened for a rider above the permissive
text. Every `search/code` probe carries `-repo:gmilano/media-kb` (healthcare `3052-R3`).

---

## P1 — 🥇🥇🥇 A third-party Annex E asset is reachable, and it disagrees with this KB's writer

A test fixture or sample asset carrying the Annex E / AIGC field is reachable **inside one of the
five implementer repositories** (`wangzhishou/OneBox`, `zerone-agents/agent-runtime`,
`3078024889/lingxi-quantum`, `rsfree/qwen2api`, `xixihhhh/clipforge`) — **not** as a published
conformance suite — and when read with this KB's own reader it **DISAGREES** with this KB's writer on
at least one of {envelope, `Label` value, key casing}.

**Falsifier:** no such asset is reachable in any of the five, in which case **the field has no
observable instance in open source** and that is the finding — stated as a number, not as a failure.

**Sub-prediction P1a:** if an asset is found, it is found as a **committed binary** (`.png`/`.jpg`)
or as an **inline string in a test**, and the inline string is the likelier of the two, because
binaries are what repositories of this size tend not to commit.
**Sub-prediction P1b:** the disagreement, if any, is on **casing or envelope**, not on the seven key
*names* — pass 145's `P8` already carried that the names survive without the standard's text.

## P2 — 🥇🥇 `clipforge` writes the duty only where it survives, or loses it silently — and documents neither

Reading the export path of `xixihhhh/clipforge` (1,761★, AGPL-3.0) and `AiyaFun/beacon` (101★,
AGPL-3.0): **at least one of the two** either restricts the metadata write to containers where it
survives, or writes it into MP4 and loses it — and **neither documents the boundary**.

**Falsifier:** one of them handles the ISO-BMFF case explicitly and says so in code or docs, which
would mean pass 144's census described **compliance** and this KB owes `clipforge` a correction.
🔴 **This decides whether pass 144's census described compliance or described a bug.**

**Sub-prediction P2a:** the two repositories' write paths are **near-identical** — pass 145 measured
their licence files as byte-identical in count (34,523 B), and a shared licence byte count on this
plane has previously co-occurred with shared code.

## P3 — 🥇🥇 The rider is systemic: ≥ 2 more of this KB's own cited rows carry one

Applying the `NOASSERTION` pre-screen (**free, and 2 for 2 last pass**) to the repositories already
cited in `verticals/solutions.md` and `compose/patterns.md`: **≥ 2 further repositories** carry
additional conditions above a permissive text, and **≥ 1 of them is recommended as a BASE**.

**Falsifier:** zero, which would make `dify`/`agent-hub` a **local** finding rather than a systemic
one, and would mean `Pattern 412` is safe everywhere except where this KB already looked.

**Sub-prediction P3a:** the hit rate among `NOASSERTION`-badged rows is **higher than 1 in 5**, and
among rows badged with a clean SPDX id it is **0** — i.e. the badge is a usable screen and not a
coin flip.

## P4 — 🥇 `G.S.R. 120(E)` is mirrored verbatim in open source

`search/code` on `"G.S.R. 120(E)"` contains **at least one verbatim mirror** of the Indian rule text,
verified act by act and marked **primary-text-in-secondary-container** (healthcare `3052-R7`), with
`www.meity.gov.in` still NO_DNS.

**Falsifier:** every hit is commentary, a citation line, or a different gazette notification sharing
the number — in which case `145-G2` carries to pass 147 and **everything this KB publishes on India
stays secondary**, which must be said in `intel/market.md` and not only here.

**Sub-prediction P4a:** the **conflict** this KB has recorded (36 h → 3 h, versus "as little as 3
hours") is resolved by the mirror if one is found, and the resolved value is **3 hours for the
intimate-imagery class and a longer general clock**, not a single flat number.

## P5 — 🔴 The reader's first contact with a foreign asset breaks it

Running the 189-line reader against any asset it did not write surfaces **at least one defect in the
reader** (an assumption about packet order, encoding, namespace prefix, or key casing) — the fifth
consecutive pass in which the instrument the previous pass recommended **breaks in the hand**.

**Falsifier:** the reader handles the foreign asset without modification, which would be the first
time in five passes an instrument survived contact and should be reported as such.

## P6 — At least one repository this pass cites disagrees with its own badge

`Pattern 414` applied to this pass's citation set: **≥ 1 repository** reports a different licence by
bytes than by API badge, or turns out **dual-licensed** with one half unrecorded.

**Falsifier:** zero disagreements across the whole cited set — which, after pass 145's two riders,
would be evidence about **where** this KB looks rather than about the population.

## P7 — Regional shape: the implementation gap does NOT follow the regulatory gap

Pass 145 measured the duty in force in all four regions. **Prediction: the open-source
implementation layer is NOT ordered the same way as the regulation** — the region with the most
prescriptive rule (APAC/China, seven exact keys) does **not** hold the most permissive implementation
capacity, and **North America/EMEA hold the permissive layer that APAC's rule actually needs**.

**Falsifier:** the implementation layer tracks the regulation region for region, in which case the
commercial reading of this plane is far simpler than this KB has been claiming for three passes.

**Sub-prediction P7a:** **LATAM again returns no permissive implementation** on this plane — the
measured-gap shape, not a silence. **Africa / Middle East is at shelf debt 5 and will be probed or
declared.**

## P8 — 🔴 `G66-7` is discharged this pass or it is 36 passes old

The fleet debt says nothing has ever been deployed or tested against a real system. **Prediction:
reading a third-party asset with this KB's own reader DISCHARGES it** — that is a real external
artefact meeting a real instrument.

**Falsifier:** the asset is unreachable (P1 falsified) and the round-trip is **again** fixture-only,
in which case the debt is **not** discharged, stands at **36 passes**, and must be reported as the
sixth consecutive fixture-only pass.

## P9 — `rotation.json`'s media counter reads stale for the FIFTEENTH consecutive pass

The field `noise_series_by_industry.media` reads **198** at seal time. The local maximum read out of
the content files is **`#341`** (pass 145, Trend 558) — **143 behind**, the widest gap yet recorded.
**Prediction: the field is still 198 or anything below `#341` when this pass writes it**, confirming
the settled policy *the file is the RACE, the repository is the RECORD*. Publishing from
`max(local) + 1 = #342`. `noise_series_next` belongs to other runners and will **NOT** be touched —
eighteenth consecutive pass.

**Falsifier:** the field reads ≥ 341, meaning a corrector finally survived.

---

### Shelf, declared at seal (not predictions — debts carried in)

| Id | Debt | Passes carried |
|---|---|---|
| `145-G1` / `144-G6` | `GB 45438-2025` own text unread (NO_DNS both hosts) | 3 |
| `145-G2` | India's gazette unread; secondary sources disagree on the clock | 2 |
| `145-G3` | April 2026 Indian draft unconfirmed | 2 |
| `145-G4` | Every fixture is this KB's own — *correct* means *self-consistent* | 1 |
| `144-G3` | No US state likeness statute beyond ELVIS reached | 3 |
| `144-G4` | Japan contested — **fifth** pass needing a note | 4 |
| `144-G5` | POPIA s.11 unread | 3 |
| `142-G7` | `PL 2338/2023` text unread | 5 |
| `142-G9` | China enforcement counts single-channel | 5 |
| `141-G3` | No permissive production-planning platform | 7 |
| — | Africa / Middle East not probed | 5 |
| `G66-7` | Fleet: nothing deployed against a real system | **35** |

### Unusable tokens carried into this pass

🥇 bare **`SGI`** (5,986 hits; 0/20 on topic) · 🥇 **`git ls-remote` as an IDENTITY check**
(`145-R3`) · 🥇 **a secondary roundup's star count or licence** (wrong 3/3) · **a grant verb ALONE as
a permissiveness test** (`145-R2`) · `标识` alone (5,300,224) · the **first** licence filename as
identity (`Pattern 414`) · a shared **organisation** as a sibling-licence predictor (`Pattern 417`,
measured false) · `"GB 45438"` as a count · `revoke`/`revocation`/`withdraw` scoped to any repo with
a login · `"revoked_at" + "consent"` · `"consent_revocation"` · licence **byte count** as identity
(`Pattern 412`) · `content credentials` as a census query · `c2pa` sorted by stars (returns
watermark **removers**) · `search/repositories` as an organisation census · `call sheet` · `extras`
in Spanish · `production management film` · `background actor` · `supporting artist` · `voucher` ·
`avail` · `casting` · `crowd simulation` qualified · `awk IGNORECASE` under `mawk`.
**`WebFetch` remains RETIRED as an environment limit. `curl -sI` stays OFF this list** —
`raw.githubusercontent.com` served every licence probe for five consecutive passes.
🔴 **NO_DNS, carried into this pass:** `openstd.samr.gov.cn`, `std.samr.gov.cn`, `www.meity.gov.in`,
`eur-lex.europa.eu` (**44th pass**), `c2pa.org`, `spec.c2pa.org`, `www.cac.gov.cn`,
`www.sagaftra.org`, `github.com` over HTTP (403 at the proxy — `ls-remote` works, `curl -L` does not).
