---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 171 — predictions, SCORED

**7 HIT · 2 REFUTED · 2 SPLIT · 2 HELD.** Full table in `intel/trends.md` (`## Scorecard — pass 171`).

> 📌 **The headline is `171-P2`, and it cost nothing.** Pass 170's nomination 1 asked for an as-of
> column on the licence cell. Before building one, this pass tested the as-of claim this KB **already
> ships**: *"Every row below was verified on 2026-11-21."* It was false above **5,976 of the 6,041
> rows** it covered — **98.9 %** — and `git blame` proved it with **no network call**.
>
> 📌 **The remedy was to delete a sentence, not to add a column.** A census-dated column stamps every
> row with the day the gate last ran and says nothing about a row written in pass 131. The repair took
> `make asof` from **3 accusations to 0 by changing the content**, which makes it the first rule in
> this KB measured to move its own output — the property `170-P2` found pass 169's withholding lacked.
>
> 📌 **Thirteenth consecutive pass in which a refuted or split line produced the headline.**

| id | claim | verdict | measured |
|---|---|---|---|
| `171-P1` | ≥ 2 relicensings among the 50 most-cited, ≥ 1 crossing | ⚠️ **SPLIT** | 2 found, 1 crossing (`mcp-for-blender` MIT→GPL-3.0; `directus`→MSCL-1.0) — **both already correct here**; **0 new defects in 47 live re-reads** |
| `171-P2` | ≥ 1 row postdates the header above it | ✅ **HIT** | **5,976 / 6,041 = 98.9 %**, three files, zero network calls |
| `171-P3` | a ≤ 1-day window shows no oracle drift | ✅ **HELD** | no live/oracle disagreement; warrant moves to `171-P2`'s mechanism as sealed |
| `171-P4` | SB 1050 text reachable **and** ≥ 1 class error | ⚠️ **SPLIT** | reachability **REFUTED** (host blocked 000 real *and* invented; corpus **0 files for 2026** vs 2,268 must-hit). Class arm **HIT ×2** |
| `171-P5` | Decree mirror exists, contains the marking split | ✅ **HIT** | **3 mirrors**, 법령ID **015032**, Art. 23 byte-identical ×2, **워터마크 = 0 in the Decree too** |
| `171-P6` | nomination 4 declined in the seal, with budget | ✅ **HELD** | declined; re-nominated with page arithmetic; no partial sweep published |
| `171-P7` | instrument breaks ≥ 1, KB right where accused (15th) | ✅ **HIT** | **7 breaks**; KB right in all, incl. **47/47** licence re-reads |
| `171-P8` | LATAM not thinnest (11th), said per axis | ✅ **HIT** | 1st coverage · joint-1st source grade · last ownership · last reachability |
| `171-P9` | a roundup wrong on licence/stars/last-push | 🔴 **REFUTED as a discovery** | every error found was **already recorded by pass 170**; the one new probe returned **422** on a repo `git ls-remote` proves alive |
| `171-P10` | rot < 1 %, controls printed, no `curl -sI` | ✅ **HIT** | **30/30 alive, 0.0 %** — ⚠️ and the no-`curl -sI` clause's **premise was wrong** (Trend 797) |
| `171-P11` | empty regions written as informed gaps with queries | ✅ **HIT** | Japan / Brazil / Argentina / Colombia all searched — 🔴 **none returned zero** |
| `171-P12` | nothing reported outward (20th) | ✅ **HELD** | nothing filed, mailed or reported |

## The two results that should change the next pass

**`171-R1` — a refusal belongs to a host, not to a method.** Sixteen passes carried *"`curl -sI` is
unusable, 403 for everything"*. Measured with a control pair, it discriminates **200/404** on
`raw.githubusercontent.com` and fails closed with an identical **403** for a real and an invented
repository on `github.com`. The rule was true of its evidence and false as written, and it is the
**second** reproduction of pass 167's scope-vs-endpoint finding. A rule re-asserted every pass is
re-asserted, not re-tested.

**`171-R3` — a sweep's zero is a statement about the sweep.** Pass 162 found a time-scoped MIT grant.
Pass 163 swept 1,384 MIT rows for more, found zero, and retired the class as *"a curiosity"*. But it
swept for **licence text**, and the other half of the class — `170-D1` — leaves **no trace in the
licence file**. Pass 170 then re-announced the retired class as new. **Both passes were right about
their measurement and wrong about its reach**, and the cost was nine passes.

## What this pass owes the next one

`make asof` reports **47 historical as-of claims** inside dated pass sections and declines to accuse
them, on the ground that they were true of their own section when written. **That ground was asserted,
not measured** — which is the exact move this pass criticised in pass 163. Nomination 2 of pass 172
makes it a prediction with a falsifier.
