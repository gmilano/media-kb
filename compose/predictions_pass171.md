---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 171 — predictions, sealed before the first search

> **Plane: the AS-OF plane.** Pass 170 found the first two upheld licence defects in this KB's
> history and they were *opposite in kind*: `170-D1` (`mosys/opentrackio-cpp`) was **correct when
> written** and went stale when the project relicensed; `170-D2` (`ColinGPT9/clips-studio`) was
> **never true**. Nomination 1 names the consequence: in a licence column with no **as-of** date,
> **decay and invention are indistinguishable**, and the KB cannot tell a client which one it is
> holding. This pass tries to date the column, and — the part nomination 1 did not ask for — to find
> out *whose* date the column actually needs.
>
> **Order of operations, third consecutive pass (procedure, not event):**
> `add_repo access:"push"` → `make hooks` → **this seal commit** → first search.
> Measured before sealing: `make hooks` reports SOURCE/INSTALLED/EXECUTABLE on
> `compose/code/p170-symmetric-grant/pre-commit` (1,981 B), and `make gate` exits 0 at
> **DEFECTS: 0 / ACCUSATIONS: 0** over 4,143 repos and 5,121 rows — **against a COMMITTED ORACLE**,
> which is `165-R9` by construction and is the opening this pass is built on.
>
> Noise series: `rotation.json`'s `media` field reads **198** on open; the maximum noise id actually
> present in these files is **`#642`** (Trend 795). Pass 171 publishes from
> **`max(198, 642) + 1 = #643`**, never from the field — gaming's rule, and a **seventh**
> consecutive pass of stale counters it protects against. Unit counters read from the files, not
> from memory: Trend **795** → 796, Pattern **498** → 499, pass dir `p171-as-of/`.

| id | claim | falsifier |
|---|---|---|
| `171-P1` | **Nomination 1, its letter: re-verifying the licence of the ~50 most-cited repositories in this KB finds ≥ 2 projects that have RELICENSED since their row was written, and ≥ 1 of them moves between permissive and copyleft.** Mandatory, from the nomination: read the file **and** the `NOTICE`, never the badge alone — `170-D1` was only provable from `NOTICE` prose | 0 relicensings, which makes `170-D1` a **singleton** and the as-of column unnecessary on this corpus |
| `171-P2` | *(mine, the pass's own axis)* **The as-of date this KB needs is the ROW's, not the census's — and the KB already ships a FILE-level as-of that is false for part of its own file.** `agents/top.md` carries the header *"Every row below was verified on 2026-11-21"*. Claim: **≥ 1 row now under that header was added to the file AFTER 2026-11-21**, provable from `git log -S` without one network call, so a row inherits a verification claim about a date on which it did not exist | every row under the header predates 2026-11-21, which would make the file-level as-of sound and the schema defect purely prospective |
| `171-P3` | **The one-day window is too short to show decay, and saying so is the result.** A fresh live read of the same corpus pass 170's committed oracle was built from disagrees with that oracle on **0** repositories. If so, the as-of column cannot be warranted by census-vs-census at this cadence and must be warranted by `171-P2`'s mechanism instead | ≥ 1 disagreement at a ≤ 1-day window — which would mean the oracle decays faster than this KB republishes and every gate run inherits it |
| `171-P4` | **Nomination 3: the chaptered text of California SB 1050 (Chapter 246, Statutes of 2026) is reachable** — by `search/code` mirror or by a host that answers — **and ≥ 1 characterisation in this KB's North America section is wrong in CLASS, not in date**, as the Korean reading was | every characterisation survives primary reading — the first time secondary sourcing has held up in this KB |
| `171-P5` | **Nomination 2: `search/code` finds a mirror of the Korean Enforcement Decree (인공지능 기본법 시행령) and it contains the invisible/visible watermark split press reports attributed to the Act.** Probe by the Decree's own 법령ID, not the Act's `014820` | no mirror — in which case the method layer is recorded as **unresolvable through this session's channels** and `Pattern 497` must say so where a studio reads it |
| `171-P6` | **Nomination 4 is DECLINED a second time, in the seal, with its budget stated — and the decline is honest rather than silent.** The 746-owner sweep needs `per_page=100&page=N` over ≥ 8 pages plus a per-owner repo read; a pass that owes a live licence re-read, two primary texts and a four-region sweep cannot also afford it. **Two honest declines beat one padded sweep** — the nomination says so itself | it is executed, or dropped without being re-nominated |
| `171-P7` | **My instrument breaks ≥ once, and wherever it accuses this KB the KB is right — a FIFTEENTH consecutive pass** | the instrument is clean, or an accusation against the KB is upheld |
| `171-P8` | **LATAM is not the thinnest region, an ELEVENTH consecutive pass** — and per `167`'s correction, thinnest is said **per axis**, never as a global word | LATAM thinnest on every axis measured |
| `171-P9` | **A secondary roundup is wrong about licence, stars or last-push again** — three passes running it has been at least one of the three | every roundup claim checked is correct on every column |
| `171-P10` | **Link rot < 1 %** across every repository this pass cites, by `git ls-remote` with a real/invented control pair printed — never `curl -sI`, which is **403 for everything through this proxy, a SEVENTEENTH pass** | ≥ 1 % rot, or no control pair printed |
| `171-P11` | **Every region that returns nothing is written down as an informed gap, by name, with the query that found nothing** — `Japan`, `Brazil`, `Argentina`, `Colombia` are the standing four | a region returns nothing and the file is silent about it |
| `171-P12` | **Nothing reported outward — a TWENTIETH pass under `152-R0`.** An unattended pass may BUILD and may not PUBLISH outward | anything is filed, mailed or reported |

## What would make this pass worth reading

Nomination 1 asked for a column. **`171-P2` and `171-P3` together ask whether that column can be
filled by anything this KB actually does.** A census-dated column (`171-P3`) is dated by the day the
gate last ran, which in this KB is *today* on every row — it would stamp 4,143 repositories with one
date and tell a client nothing about the row written in pass 131. A **row**-dated column
(`171-P2`) is the only one that distinguishes `170-D1` from `170-D2`, and the test of whether this
KB can keep one is whether the file-level as-of it *already ships* is true. If it is false for even
one row, the prose header is not an as-of date — it is a decoration, and it has been read as data.

`171-P3` is sealed in the direction I expect to be **boring**, deliberately. A one-day window should
show nothing, and a pass that predicted movement there and found it would be reporting its own
cache. The interesting outcome is the falsifier: if the oracle has already moved under a day, then
`make gate`'s clean exit is a statement about a snapshot and not about the catalogue.

And `171-P6` is a prediction about **restraint for the second time running**. Nomination 4 has now
been declined once in a seal and scored as HELD. Declining it again — in writing, before the pass
begins, with the page arithmetic stated — is the only way a nomination list stays a budget. The
failure mode it guards against is not laziness; it is a half-sweep published as an axis, which is
`165-R5` (a figure without its instrument).
