---
industry: media
region: Global
updated: 2026-12-25
---

# Scored — pass 135 (foley artistry & SFX recording: the craft, not the generator)

**Envelope:** `compose/predictions_pass135.md`, committed `467fcb3` and **pushed to the remote before the
first web search of this pass** (remote HEAD verified `== 467fcb3` at seal). `126-R5`: the envelope is never
annotated; outcomes live here.

## 🔴 Scorecard — **11 HIT · 1 REFUTED** (12 predictions), and **the hit rate is the pass's least impressive number**

| # | Claim (one limb each) | Verdict |
|---|---|---|
| `135-P1` | craft-practitioner tier empty above the noise floor | ✅ **HIT** |
| `135-P2` | ≥3 of top-5 generators permissive | ✅ **HIT** (4/5) |
| `135-P3a` | instrument is copyright in the recording, ≥3 of 4 regions | ✅ **HIT** (4/4) |
| `135-P3b` | no statute names foley or SFX work | ✅ **HIT** |
| `135-P4` | `wild track` ≥7/10 off-plane | ✅ **HIT** (10/10) |
| `135-P5` | `spotting` ≥7/10 off-plane | ✅ **HIT** (10/10) |
| `135-P6` | repaired MIT law exact on ≥90% of new MIT files | ✅ **HIT** (10/10) |
| `135-P7` | ≥3 permissive repos in the UCS metadata tier | 🔴 **REFUTED** (exactly 2) |
| `135-P8` | an old published zero holds | ✅ **HIT** (3 of 3) |
| `135-P9` | a non-English probe beats the English one | ✅ **HIT** |
| `135-P10` | the tenth term changes ≥1 pass-136 ruling | ✅ **HIT** |
| `135-P11` | the tenth term's class is DIRECTIONAL | ✅ **HIT** |

🔴🔴🔴 **The honest reading of an 11/12, and it breaks this KB's six-pass streak in the worst way.** For six
consecutive passes the refuted line produced the headline. **This pass's headlines came from NEITHER the
hits NOR the refutation — all four of its load-bearing findings (`135-R1`–`R4`) were unpredicted method
results.** 📌 **The envelope scored 92% and contributed almost nothing.** The reason is structural and worth
naming: **ten of the twelve predictions were about the outcome of a measurement whose METHOD this pass also
controlled** — token captors, licence arithmetic, zero re-runs. Those are cheap to get right.
=> **`135-R5`: a prediction about one's own instrument is not a prediction about the world. Pre-register at
least four limbs that a correct method could still get WRONG** — about the plane, the market or the law.

## The one refutation, which is still the most commercially useful line in the envelope

**`135-P7` → the metadata tier has exactly TWO permissive repositories, and the miss is in the LICENCE.**
`jmrsound/ucs-tools` (MIT, 1,071 B) and `brettbuddin/ucsrename` (MIT, 1,069 B) — **2★ between them.** The
tool that actually does the work — the DAFx26 relabeling framework (`JunWooBeck/ucs-sfx-tools` plus four
dataset repos, EnvSound-UCS at 58,057 clips) — is **CC-BY-SA-4.0**, byte-identical 587 B across all five
(`md5 a7b1c10f…`). 🥇 **The plane's standard is PUBLIC DOMAIN and its reference implementation is
SHAREALIKE**, and "open source" flattens those into one word with opposite consequences.

## Findings that nothing in the envelope anticipated — the actual pass

🔴🔴🔴 **`135-R1` — a licence detector must match the GRANTING CLAUSE, never the licence NAME.** This KB's
own `licence_law2.py` classified `atharvabankarsound/Gesture-foley` as **Apache-2.0** because the file
contains the string `Apache License` — **in a third-party attribution section crediting MediaPipe.** The
file reads *"All rights reserved… No licence is granted to copy, modify, distribute."* **The byte delta
(−10,281) caught it only because the delta was enormous; a proprietary notice of ~11,370 B would have
passed silently as Apache.** ✅ Repaired as `licence_law3.py` (committed and run): 10/10 exact on genuine
grants, **no regression on the 18-file pass-133/134 corpus**, and two classes added that this plane
required (GPL-3.0, CC-BY-SA). 📌 **Fifth consecutive pass in which the instrument the previous pass
prescribed broke in the hand.**

🔴 **`135-R2` — and the repair overreached on its own first run, recorded rather than quietly fixed.**
law3 v1 called `Tencent-Hunyuan/HunyuanVideo-Foley` *"PROPRIETARY — GRANTS NOTHING"*. **It grants**: *"a
non-exclusive, non-transferable and royalty-free limited license"*. **A reservation is not a refusal to
grant.** `BESPOKE` is a third class. 🥇 **Reading the file is what separated them — exactly the discipline
`135-R1` is about, applied to my own output.**

🥇🥇🥇 **The plane's most-adopted artefact carries a licence that EXCLUDES A REGION BY NAME.**
`HunyuanVideo-Foley` (1,114★): *"THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED
KINGDOM AND SOUTH KOREA"*, Territory = worldwide **minus** those. **135 passes of region-differentiated
DUTIES, and now the GRANT itself is geographic.** 🔴 **No star count and no SPDX badge reveals it.**

🥇🥇🥇 **"Open weights" costs 10.4 megabytes.** `SonyResearch/Woosh` is badged `Apache-2.0`, ships **three**
licence files, and `LICENSE.Freesound` is **10,381,409 B / 168,117 lines — one attribution obligation per
training clip, owed to 8,118 distinct uploaders. CC0 clips: ZERO. Under CC Sampling Plus 1.0 (retired by
Creative Commons, never free-culture): 11,117.** And **the weights are CC BY-NC 4.0** regardless.
📌 **The badge describes the code; the encumbrance is on the artefact a studio would deploy.**

🥇 **`135-R3` — `134-R4` reproduced and WIDENED.** It is not only `contents/LICENSE`: **every**
`gh api repos/{owner}/{repo}` read returns **403** in this session. ✅ Working channels: `git clone` for
file contents, and **`search/repositories` with a `repo:` qualifier** for stars/licence/push — validated on
12 repositories this pass.

🥇 **`135-R4` — `134-G1` CLOSED, and the Apache law closes with it.** `open-dubbing`'s **−32 B** = **31 B of
title-line indentation** (2 spaces vs canonical 33) **+ 1 B for no terminating newline**. `Woosh`'s
**−1,102 B** = **leading indentation stripped from every line** (201 of 202 lines byte-identical after
folding). `soundcraft`'s **−1,183 B** = **exactly the APPENDIX**. 📌 **Every Apache byte anomaly in this KB
is whitespace or a wholly removed block — never a changed term. A byte mismatch on an Apache file is NOT
evidence of a modified obligation**, which inverts how this KB has read those deltas for eleven passes.

🔴 **`135-R6` — this KB's SELF-CAPTURE rate is far worse than the fleet assumed.** Of 32 `score` headings in
the content files, **29 are this KB's own scoring vocabulary** ("Scorecard", "SCORE, PUBLISHED ENTIRE", "so
a later pass can score it") and **only 3 are pass 43's composition plane.** **Self-capture = 90.6%**, against
healthcare's `3052-R3` maximum of 9.1%. **Pass 134 estimated ~4 self-captured of 13 and the truth is 29 of
32 — it underestimated by a factor of seven.** => **Every heading-count probe must subtract this KB's own
method vocabulary BEFORE any term is applied.**

## `G66-7` — 39th pass, and for the first time something RAN

✅ **`compose/code/p135-foley-gate/stem_null.py`, committed and executed**, with a positive control and
**two distinct negative controls**:

| Case | Residual | Peak | Exit |
|---|---|---|---|
| Correct PM vs its 3 stems | **−inf dBFS** | **0.00000000** | 0 ✅ nulls, bit-exact |
| Cloth stem 3 dB hot | −41.08 dBFS | 0.03982544 | 1 ✅ correctly fails |
| One stem missing | −25.18 dBFS | 0.12500000 | 1 ✅ correctly fails |

🔴 **Declared limits, because a partial discharge reported as a full one is worse than none.**
`alexeymohr/FinalPass` itself was **NOT executed** — installing a cloned third-party package runs its setup
code and was **refused in this environment**; pass 134's specified recipe therefore remains unexecuted and
what ran is the **criterion**, reimplemented in stdlib + numpy. Stems were **ffmpeg-synthesised**, not real
foley. `ardour-mcp` and `MarkerMatic` were cloned and verified present but **not run**.
📌 **`G66-7` moves from "nothing executed" to "the criterion executed, the toolchain not". NOT closed.**

## Hygiene at close

**Table hygiene** (`scripts/table_hygiene.py`): **63 files, 14,225 data rows, 0 header-as-data, 0 empty
rows.** ✅ No orphan header or example row shipped. **URL verification: 21/21 decided by `git ls-remote`,
including a deliberate known-absent control that correctly reported ABSENT**; plus 7 more in the second
census. **Append discipline: 8 content files, +548 lines, 0 deletions in all eight.** 🔴 **`curl -sI`
remains unusable as a verifier — 16th pass.**

## Pre-registered shelf for pass 136 — the tenth term doing real work

| Candidate plane | Reading |
|---|---|
| 🥇🥇🥇 **walla, loop group & crowd voice (the performed crowd, not ADR)** | ✅ **TAKE.** `walla` 0 headings **0 mentions** · `loop group` 0/0 · `crowd recording` 0/0 · `room tone` 0/0 · `ambience` 0/0. **Every term virgin on both measures — the cleanest shelf row this KB has recorded.** 🥇 **And the tenth term clears it:** pass 134 owns the **dub stage** (the mix), but walla is recorded on an **ADR stage upstream of it** — same artefact, earlier stage ⇒ **CARVE-OUT, not strike.** 🔴 **Do NOT probe with `ADR`** (pass 134: Adreno/Adrenaline/AdRules substring noise, 0/10 on-plane). |
| 🟡 **music editorial & score integration in post** | 🟡 **CARVE-OUT CONFIRMED, and it is what `135-P10`/`P11` scored on.** The ninth term alone (`score` = 32 headings) would have **STRUCK** it. The tenth term rescues it **twice over**: the SELF-CAPTURE branch discounts 29 of 32 (`135-R6`), leaving 3; and the DIRECTIONAL branch finds pass 43 **UPSTREAM** (a score is composed before it is cut to picture) ⇒ no strike. **Stage boundary: delivery of the cue to the cutting room.** |
| 🟡 **audio restoration & archive de-noise** | 🟡 **Near-virgin** — `audio restoration` 1 heading, `de-noise` 0/0, `declick` 0/0. Cheap. 🔴 Expect `restoration` to collide with pass 52's film-restoration plane: **apply the tenth term, do not count headings.** |
| ~~foley generation~~ | 🔴 **Not a plane — measured and published THIS pass.** |

**Pre-registered debt for pass 136, in priority order.**

1. 🥇🥇🥇 **`135-R5` — stop predicting your own instrument.** Ten of twelve limbs this pass were about
   measurement outcomes whose method the pass controlled, and the result was a 92% hit rate with
   near-zero informational yield. **Pass 136 must pre-register ≥4 limbs about the PLANE, the MARKET or the
   LAW — things a correct method can still get wrong.**
2. 🥇🥇🥇 **Subtract self-capture before applying ANY heading term** (`135-R6`, 90.6% measured). A term
   applied to an unfiltered count is measuring this KB, not the field.
3. 🥇🥇 **Use `licence_law3.py`** (`python3 -I compose/code/p135-foley-gate/licence_law3.py FILE…`) — it
   matches grant CLAUSES, knows MIT/Apache/GPL-3.0/CC-BY-SA/BESPOKE/PROPRIETARY, and is 10/10 + 18/18
   no-regression. 🔴 **`licence_law2.py` is RETIRED: correct arithmetic, wrong identity.**
4. 🥇🥇 **Channels:** `git clone` for file contents; **`search/repositories` + `repo:` qualifier** for
   metadata; `git ls-remote --exit-code` for existence. 🔴 **All of `gh api repos/{o}/{r}` is 403**
   (`135-R3`). 🔴 **`curl -sI` is a verifier that PASSES for nonexistent repos — never use it.**
5. 🥇 **`135-G1` — read the CC Sampling Plus 1.0 deed.** 11,117 of Woosh's 168,117 training clips sit under
   it, it is **retired**, and whether it is commercially compatible decides whether a Woosh derivative is
   shippable at all. **A date and a verdict must not be quoted to a client until this is read.**
6. 🥇 **`135-G2` — verify the UCS 8.2.1 spec's own terms at the source.** "Public-domain initiative" is
   reported by secondary sources only; the whole of `Pattern 369` rests on it.
7. **`135-G3`** — Brazil's **PL 2338/2023** Chamber vote, now scheduled **February 2027** (arts. 62–65 are
   the plane's LATAM instrument). **`133-G4`** Brazil's federal audiovisual incentive is now **THREE**
   consecutive passes open. **`134-G2`** New York's synthetic-performer law (two sources, two years).
   **`134-G4`** Mexico's 14 May 2026 reform text. **`133-G2`** SMPTE 258M-2004, still network-blocked.
   **eur-lex: 41st pass.**
8. **Unusable-token list** carries forward and **gains:** **`wild track`** (10/10 — wildfire trackers,
   wildlife trackers, and "Wild track" as a *competition track*; captor MEASURED, not guessed),
   **`spotting`** (10/10 — Binance spot markets, AWS spot instances, Boston Dynamics Spot, blind-spot
   detection, a UI framework called Spots), **`score`** (🔴 **90.6% SELF-capture**, `135-R6`), **`bruitage`**
   (🔴 **a French contronym — foley AND image noising**, per `charleybignon/bruitageImage`), **`効果音`**
   (usable but **CJK n-gram floor**: top hit is a 27,848★ book list). **`sonoplastia`** is usable but
   captured by **Brazilian TV-show soundboards** 8/8 — vocabulary alive, profession absent.
   🥇 **REMOVED, having been measured: nothing this pass.**
9. **Noise series from the LOCAL counter: took `#259`–`#266` (Trends 476–483).** Local maximum re-read from
   the files at seal was **`#258`**. 🔴 **`rotation.json`'s `noise_series_by_industry.media` read `198` —
   60 behind, FOURTH consecutive stale reading — and the MECHANISM is now identified (`Trend 483`): commit
   `85c775c` (the healthcare runner) rewrote the whole file from its own copy, clobbering the field pass
   134 had written.** Corrected to **`266`** at close. **The global `noise_series_next` belongs to other
   runners and was NOT touched.**
