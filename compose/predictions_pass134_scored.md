---
industry: media
region: Global
updated: 2026-12-25
---

# Scored — pass 134 (sound post: the dub-stage turnover)

**Envelope:** `compose/predictions_pass134.md`, committed `d201ee9` and **pushed to the remote before the
first web search of this pass** (remote HEAD verified `== d201ee9` at seal). `126-R5`: the envelope is
never annotated; outcomes live here.

## 🔴 Scorecard, and it supersedes the commit message

**5 HIT · 6 REFUTED · 1 OPEN** (12 predictions).

🔴 **The ingest commit (`c6bc583`) says "4 HIT, 5 REFUTED, 1 SPLIT, 2 OPEN". This file is the stricter and
correct tally, and the two differences are both deliberate:**
1. **`134-P5` is scored REFUTED, not SPLIT.** Its falsifier was single-limbed and it fired (3 ≤ 7).
   **The collateral confirmation — that `ADR` is unusable after all — is recorded as a finding below, not
   as partial credit.** 📌 **Debt item 2 existed precisely to stop a pass from awarding itself a fraction
   when its own falsifier fired.**
2. **`134-P10` resolved at close** rather than carrying, because the pass-135 shelf probe ran before this
   file was written.

| # | Claim (one limb each) | Verdict |
|---|---|---|
| `134-P1` | craft tier empty above the noise floor | ✅ **HIT** |
| `134-P2` | best OMF reader < 50★ | ✅ **HIT** |
| `134-P3a` | NA turnover bound by a buyer specification | ✅ **HIT** |
| `134-P3b` | every statutory duty attaches to loudness | 🔴 **REFUTED** |
| `134-P4` | `foley` ≥7/10 off-plane | 🔴 **REFUTED** |
| `134-P5` | `ADR` ≥8/10 Architecture Decision Records | 🔴 **REFUTED** |
| `134-P6` | the published MIT law holds on every new file | 🔴 **REFUTED** |
| `134-P7` | < 3 sound-post turnover repositories | 🔴 **REFUTED** |
| `134-P8` | an old published zero holds | ✅ **HIT** |
| `134-P9` | APAC yields no permissive sound-post repo | 🔴 **REFUTED** |
| `134-P10` | the ninth term strikes ≥1 pass-135 nomination | ✅ **HIT** |
| `134-P11` | the tenth term's class is DIRECTIONAL | 🟡 **OPEN** — resolves at pass 135 |

📌 **Six of twelve refuted, and five of this pass's six publishable findings came from the refutations.**
**Sixth consecutive pass of this KB in which the refuted line produced the headline.**

## The hits

**`134-P1` — HIT, and the manner matters more than the verdict.** `"re-recording mixer"`,
`"supervising sound editor"` and `"dub stage"` all returned **0** at `stars:>=20`;
`"dialogue editor"` returned **12** and **all twelve are game branching-dialogue editors**. ✅ Positive
controls in the same batch (`pyaaf2` → the 179★ head; `"audio post production"` → 56) prove the channel
was live. 🥇 **The prediction would have been scored a miss by a counter and a hit by a reader. The twelve
were read to the bottom.**

**`134-P2` — HIT by a wide margin.** Predicted < 50★; the entire OMF-reading population is **two
repositories with 5 stars between them**, and the finding that outgrew the prediction is that **neither is
permissive** (LGPL-2.1 and a bespoke modified-zlib).

**`134-P3a` — HIT.** The sound turnover is governed by the receiving house's own spec sheet; the sources
converge only on *"a studio's own spec should override the general guidance"*, and they disagree on handle
length (5 s / 6 s / 10 s), reel breakdown and AAF-vs-OMF — **which is what a buyer-written instrument looks
like from outside.**

**`134-P8` — HIT.** Two published zeros re-run verbatim returned **0 and 0**, with `ffmpeg stars:>=20` →
**3,372** in the same batch. ✅ **Debt item 6 discharged: an old zero is a cheap confirmation, and it
confirmed.**

**`134-P10` — HIT.** The ninth term struck **candidate E (audio description / described video)** on
**8 headings** — pass 94 owns the access-services plane end to end (`Pattern 12`, `Pattern 303`,
`Trend 17`, its own region sections). ✅ **Second strike the term has produced in one pass**, the first
being pass 133's own 🥇🥇🥇 nomination.

## The refutations, which are the pass

**`134-P3b` → the headline.** The pass carved `loudness` out as the plane's statutory noun and predicted
every statute would attach there. **Four regions attach statutory duties to the VOICE and none of those is
a loudness duty**: EU AI Act Art. 50 (2026-08-02), India's IT Rules (2026-02-20), Korea's AI Basic Act
(2026-01-22), Mexico's copyright/labour reform (2026-05-14). 🥇 **Combined with pass 133, this yields the
two-pass law: the instrument follows neither craft nor region but the CONTENTS of the file — the package
is a buyer's spec, the voice inside it is a statute.** 📌 **The carve-out was drawn around the duty the
pass already knew about, and it walked into the one it did not.**

**`134-P6` → the law closes.** Two misses of seven, both explained, both structural: a **second copyright
line** (+38) and a **trailing space with no terminating newline** (+1). Refactored to
`1025 + len(title) + Σ(len(cpᵢ)+1) + len(trailing whitespace)`, it is **EXACT on 8/8 new files and on
10/10 of pass 133's corpus — 18/18, or 15/15 counting MIT alone** (`licence_law2.py`, committed and run,
not described). 📌 **`1,026` was a single-copyright-line special case wearing a general case's clothes.**

**`134-P4` and `134-P5` → the same lesson from opposite directions.** `foley` was pre-registered as
*probably* unusable and is the **cleanest token on the plane (8/10 genuinely audio)**. `ADR` was predicted
to be captured by Architecture Decision Records and is captured instead by **substring noise** —
`AdrenoToolsDrivers`, `adrenaline`, `AdRules`, `ADRecon`, `Adrenaline` — with only **3/10** being ADR
tooling and **0/10** being Automatic Dialogue Replacement. 🥇 **Both predictions named a captor by
reasoning and both named the wrong one. The token's unusability and the identity of its captor are
separate questions, and only the second one can be answered by measurement.** => **`134-R5`: never
pre-register a captor; pre-register that the captor will be MEASURED.**

**`134-P7` → five repositories where fewer than three were predicted**, four of them MIT. 📌 **This and
`134-P1` resolving oppositely in one pass is not an inconsistency: the CRAFT tier is genuinely empty and
the TURNOVER tier genuinely is not.** ✅ **Open source on this plane automates a craft's OUTPUT and never
its PRACTICE** (`Trend 475`).

**`134-P9` → APAC holds the plane's code**, not none of it: four permissive stacks, the largest at
15,180★. 🥇 **And the probe was the error, demonstrably: four English probes returned 0 while `吹き替え`
returned 16 and `音響効果` returned 4.**

## Method findings not predicted at all

🔴🔴🔴 **`134-R4` is the pass's most important result and nothing in the envelope anticipated it.**
`gh api repos/{owner}/{repo}/contents/LICENSE` across 9 spellings returned **ABSENT on 12 of 12**
repositories. **All twelve were false** — an HTTP 403, because per-repository content reads are
session-scoped. **The positive control caught it; nothing else would have.** ✅ Channel that works:
`git clone --depth 1`. 📌 **Without `133-R2` this KB would now publish that twelve sound-post repositories
ship no licence.**

🔴 **`curl -sI` is worse than useless, 15th pass, and this pass found the trap**: 403 for a real
repository *and* a nonexistent one, with `HTTP/1.1 200 Connection Established` as the first line of both.
**`curl -sI URL | head -1` reports `200 OK` for a repository that does not exist.**

🔴 **`134-R2`: a licence that reads as zlib and reverses it.** `OmfooGuy/Omfoo` turns zlib's
*"would be appreciated but is not required"* into *"is required"* and adds two restrictions.
**Neither a byte test nor an SPDX badge catches this.**

**Table hygiene at close** (`scripts/table_hygiene.py`): **61 files, 14,130 data rows, 0 header-as-data,
0 empty rows.** ✅ No orphan header or example row shipped.
**URL verification:** **29/29** by `git ls-remote` (`verify_repos.sh`, committed).
**Append discipline:** 8 content files, **+787 lines, 0 deletions** in all eight.

## Pre-registered shelf for pass 135 — the ninth term applied, with its OWN limit exposed

| Candidate plane | Reading |
|---|---|
| 🥇🥇🥇 **foley artistry & SFX recording (the craft, not the generator)** | ✅ **TAKE.** `foley artist` 0/1 · `spotting session` 0/2 · `sound effects library` 0/0 · `field recordist` 0/0 · `wild track` 0/0 · `sound report` 0/0. **Craft noun 0 headings, every deliverable 0 headings.** 🥇 **And this pass MEASURED the gap it would fill: four foley *generation* models above 90★ and nothing whatever for a foley *artist*.** 🔴 `foley` itself is now known-good as a token (8/10) — **use it, do not re-probe it.** |
| 🟡 **music editorial & score integration in post** | 🟡 **CARVE-OUT, and it exposes the threshold's limit.** `music editor` 0/0 · `music cue` 0/1 · `click track` 0/12 — virgin. 🔴 **But `score` carries 13 headings, and the captor is MIXED: ~6 are pass 43's composition/publishing plane (`Pattern 85`, "score capture") and ~4 are THIS KB's own method vocabulary ("SCORE, PUBLISHED ENTIRE", "so a later pass can score it").** 📌 **The threshold says ≥3 deliverable headings strikes — but `score` is pass 43's deliverable, not this plane's, and pass 43 sits UPSTREAM (composition) of music editorial (post).** 🥇 **No term in the method distinguishes an upstream owner from an overlapping one, which is exactly the class `134-P11` sealed as the tenth term.** |
| ~~audio description / described video~~ | 🔴 **STRUCK by the ninth term: 8 headings.** Pass 94 owns the access-services plane end to end. **`134-P10` scored on this strike.** |
| ~~colour & dailies grading handoff~~ | 🔴 **STRUCK at this pass's seal: `dailies` = 12 headings** (pass 59). **It was pass 133's 🥇🥇🥇 nomination.** |

**Pre-registered debt for pass 135, in priority order.**

1. 🥇🥇🥇 **The TENTH term, and `134-P11` has sealed its class: DIRECTIONAL.** The music-editorial row
   above cannot be adjudicated by any existing term — pass 43 *owns* `score`, but upstream of the
   candidate rather than across it. 🔴 **State the upstream/downstream test before probing, as the ninth
   term was stated before ruling.** **Falsifier for `134-P11` is already live: if pass 135's missing term
   turns out not to be about the direction of the relationship between planes, it is refuted.**
2. 🥇🥇🥇 **Never pre-register a CAPTOR** (`134-R5`). `foley` and `ADR` both had their captors guessed and
   both guesses were wrong in opposite directions. **Pre-register that the captor will be measured, and
   read the top 10 to the bottom.**
3. 🥇🥇🥇 **Run the positive control in the same batch, every batch, no exceptions** (`133-R2`,
   re-earned as `134-R4`). **It stopped a twelve-row fabrication this pass.** ✅ **And add a known-ABSENT
   control as well: the matched pair is what exposed `curl -sI`'s `200` first line.**
4. 🥇🥇 **Use the repaired law and the working channel:**
   `python3 -I compose/code/p134-dubstage-gate/licence_law2.py FILE…` (18/18), licence bytes via
   `fetch_licence.sh` (clone, **not** the contents API). 🔴 **`1,026` and the single-`copyright_line()`
   reader are RETIRED.**
5. 🥇🥇 **`134-G1` — close the Apache limb or keep declaring it open.** `open-dubbing` is **32 B short**
   with the appendix present and the placeholder unfilled. **Appendix presence is worth ~1,183 B
   (measured on `soundcraft`); the 32 B is a second, unidentified term.**
6. 🥇 **Probe non-English BEFORE declaring a regional zero.** Four English probes read as an APAC vacuum;
   `吹き替え` returned 16. 🔴 **And expect the CJK n-gram floor**: 3 of those 16 were substring noise
   (`紙吹雪` confetti, `吹き出し` speech bubble) — the Japanese analogue of `44-R1`.
7. **Unusable-token list** carries forward from pass 133 **and gains:** **`dialogue editor`** (12/12 game
   dialogue editors — the sibling vertical, and the sibling is `gaming`), **`ADR`** (Adreno / Adrenaline /
   AdRules / ADRecon — substring, **not** Architecture Decision Records as predicted), **`omfi`**
   (`open-meteo`'s `.om` format and `OMFIT` fusion physics), **`score`** (🔴 **partially a SELF-capture by
   this KB's own scoring vocabulary** — the media twin of healthcare's `3052-R3`), **`stem`**
   (biology/word-stemming), **`mix`**, **`atmos`**.
   🥇 **REMOVED from the list, having been measured instead of assumed: `foley` (8/10 on-plane).**
8. **`G66-7` execution debt: 38th consecutive pass, still undischarged — but the cheapest discharge yet
   found is specified and ready to run.** `pyroqbit/ardour-mcp` (MIT) + `Ardour/ardour` (GPL-2.0+, reached
   across the MCP process boundary so the copyleft does not reach the agent) + `jms5194/MarkerMatic` (MIT)
   + `alexeymohr/FinalPass`'s stem-sum null as the objective pass/fail. **See `Pattern 368`.**
   🔴 **One blocker: `ardour-mcp`'s `LICENSE` names no grantor** (`Copyright (c) [year] [fullname]`,
   unfilled). **Prototype yes, ship no.**
9. **Highest-value unread assets, in cost order:** `134-G2` (**New York's synthetic-performer law — two
   sources, two different years; a date must not be quoted to a client until this is read**);
   `134-G4` (**the published text of Mexico's 14 May 2026 reform — "ban" vs "actionable" are two different
   products and `Pattern 367` branches on it**); `134-G3` (**the 2026 IATSE outcome on AI in
   post-production**); `133-G4` (**Brazil's federal audiovisual incentive — now TWO consecutive passes
   with an open Brazil question**); `133-G2` (**SMPTE 258M-2004, still network-blocked**).
10. **Noise series from the LOCAL counter: took `#251`–`#258` (Trends 465–472).** Local maximum re-read
    from the files at seal was **`#250`**. 🔴 **`rotation.json`'s `noise_series_by_industry.media` read
    **198** at seal — 52 behind the files and the **THIRD** consecutive pass to find that field stale —
    and is corrected to **258** at close.** 🔴 **The global `noise_series_next` belongs to other runners
    and was NOT touched.** 📌 **Pass 133 reported writing 250 into that field and the field reads 198, so
    either the write did not land or a later rotation writer overwrote it. This pass writes it again and
    records that it may not hold.**
