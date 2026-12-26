---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 158 — predictions, scored

> Sealed in `predictions_pass158.md` at commit `c52ceaa`, **pushed before the first search** and
> verified against the remote with `git ls-remote`. The presence of this file is what marks pass 158
> CLOSED, so pass 159 must read `predictions_pass159.md` as its own and number from **Pattern 462,
> Trend 679, noise `#525`** (local maxima this pass: Pattern 461 and `P71`, Trend 678, `#524`).

**8 HIT — 1 REFUTED — 2 PARTIAL — 1 NOT TESTED.** Full table, with evidence, in `intel/trends.md`
under **## Pass 158 scorecard**. Summary only here.

| id | verdict | one line |
|---|---|---|
| `158-P0` | **HIT** | nothing on disk; 560 MB re-retrieved as 158 MB sparse; 4/4 PDFs byte-identical |
| `158-P1` | **HIT** | Meta **7** C3 failures, control 0, **35 of 42** leaves |
| `158-P1a` | **HIT** | LY Corporation fails **C1 outright** |
| `158-P1b` | **HIT** | **6 of 42** in common form; strict == loose |
| `158-P2` | **HIT, to the number sealed** | YouTube **26 → 27**; 28 with `source_format` |
| `158-P2a` | **HIT** | C8 and C9 fire; Meta: 9 deficiencies against 9 failures |
| `158-P3` | 🟡 **PARTIAL** | 97.8 % retained ✅; additive for Naver, **not** for Kakao ❌ |
| `158-P4` | **HIT**, larger than sealed | **9** unrecorded instruments, not 2 |
| `158-P5` | 🔴 **REFUTED** | `afkzonagroup/rationale` — schema + builder + validator, Apache-2.0, **0★** |
| `158-P6` | **HIT** | Colombia probed-empty; 指針 **not probed**; different entries |
| `158-P7` | **HIT** | LATAM: Brazil only; Argentina a bill; CGI.br non-binding |
| `158-P8` | ⬜ **NOT TESTED** | the 指針 was not probed. Not scored as a hit (`151-R9`) |
| `158-P9` | **HIT** | three defects, **`158-D2` in the ORACLE** |
| `158-P10` | 🟡 **PARTIAL** | conclusion held (16th pass), **stated reason withdrawn** |
| `158-P11` | **HIT** | `gh api repos/…` refused 4 of 4; seventh reproduction |

**The line this pass most wanted to lose, and did.** `158-P5` was sealed for the fourth consecutive
pass predicting no generator and no schema in the wild for this duty. One exists —
`afkzonagroup/rationale`, Apache-2.0, a 1,144-line versioned schema, a 192-line builder and a
373-line validator — and it has **zero stars**. 🥇 **Four passes of "we checked" were four passes of
"we checked the top of a ranking."** The surviving claim is narrower and still true: no generator
exists for an annual platform transparency *report*.

**The line this pass did not get to test, and says so.** `158-P8` predicted the 指針's final text
would remain unreachable. **It was not probed.** Under `151-R9` "not probed" and "probed and
refused" are different entries, so it is recorded as untested rather than scored as a hit it did not
earn.

**The correction with the longest reach.** `158-P10` was sealed as "`curl -sI` remains unusable",
and it is — but not for the reason this KB has carried for fifteen passes. It does not 403 on an
allowed host; it returns **`HTTP/1.1 200 Connection Established`** for a URL that does not exist,
because that 200 is the proxy's CONNECT reply. **The old diagnosis was the safe failure mode and the
real one manufactures false positives.** Any pass that had read that 200 as verification would have
published a dead URL as verified.

**What would have made this pass a failure, from the seal:** *"scoring Meta and LY Corporation
without a control arm per report ... three documents means three chances to publish my own defect as
a regulated party's."* Three controls were built and each earned its cost: `158-D1` was caught by
Meta's control, `158-D2` was a defect **inside** LY Corporation's control, and the six-peer control
on EU sections 08/09 is the only reason an empty CSV became a finding about templates rather than a
story about a broken extractor.
