---
industry: media
region: Global
updated: 2026-12-25
---

# Scorecard — pass 132 (unit stills, publicity & the EPK)

Envelope sealed at `e2d4317`, **before the first web search**, and never annotated (`126-R5`).

## SCORECARD: **7 HIT · 1 PARTIAL · 1 SPLIT · 1 UNRESOLVED · 1 OPEN**

| # | Prediction | Verdict |
|---|---|---|
| `132-P1` | craft tier empty of agents | 🟢 **HIT** on the permissive limb · 🔴 count limb **SPLIT** |
| `132-P2` | the real software is inherited metadata tooling | 🟢 **HIT** |
| `132-P3` | duty contractual in NA, statutory elsewhere | 🟢 **HIT**, 4/4 regions |
| `132-P4` | `likeness` = shared WORD, not shared DEVICE | 🟢 **HIT** |
| `132-P5` | the EPK has no open machine-readable spec | 🟢 **HIT**, and stronger than sealed |
| `132-P6` | licence formula holds at n ≥ 6 | 🟡 **PARTIAL** — MIT closed after correction, Apache UNRESOLVED |
| `132-P7` | LATAM: no artefact, but a codified image right | 🟢 **HIT**, both clauses |
| `132-P8` | `肖像权` code-visible | 🟢 **HIT** (15,296) |
| `132-P9` | nothing writes approval state into image metadata | 🟢 **HIT**, function named in advance |
| `132-P10` | ≥1 official host fails | 🟢 **HIT** — **6 of 6 failed** |
| `132-P11` | a term remains uncollected | ⏳ **OPEN** — pass 133 decides |

### `132-P1` — HIT on the limb that matters, SPLIT on the limb I mis-specified

🟢 **"ZERO are both permissive and ≥10★" — HIT, unambiguously.** The craft tier contains exactly one
repository (`kristijanbancic/Still-Photographer`, **no licence, 0★**) and it is **a working photographer's
portfolio, not software**.

🔴 **"Fewer than 5 on-plane repositories in total" — SPLIT, and I am not scoring it a hit.**
`electronic press kit` returned **173**, and the EPK is this plane's own named deliverable. I ruled those
off-plane on a ground the envelope never stated — that **every one belongs to a musician** — and that
ruling is a finding (`132-R2`) invented *after* the number arrived. 📌 **A prediction that needs a new
category to stay true has not been confirmed; it has been rescued.** The honest statement: **the film
limb of the plane has 1 repository and the music limb has 173, and my sealed count did not know the plane
had two limbs.**

### `132-P2` — HIT

Twelve of fifteen published foundation rows are photo-metadata tier, and the "already catalogued" clause
is satisfied from the **pre-pass tree** (`e2d4317`), not from the working copy: `Exiv2` **6 hits**,
`exifr` **1**. 🔴 **`pyexiv2`, `Ashampoo/kim`, `naturtag`, `PhotoScribe`, `photosmeta` and
`exiftool-json-db` all read 0 pre-pass and are new.** The craft-specific artefact is 0★ as predicted.

### `132-P3` — HIT, and it survives as a LAW rather than a list

**North America: contractual** (SAG-AFTRA approval / kill rights; NO FAKES still a bill and reaching
replicas, not photographs). **EMEA: statutory and layered** (national image rights + GDPR + AI Act
Art. 50 from 2026-08-02). **APAC: codified** (民法典 1018–1020) **and judge-made** (Japan, no statute).
**LATAM: codified and strict** (BR CC 20 + STJ Súmula 403; MX LFDA Art. 87 from 2026-05-14).
🥇 **And pass 131's union law survives with its sign inverted: where the party bearing the risk has
bargaining power the duty is bargained, where it does not the duty is legislated.** 🔴 **Scored on
secondary sources throughout — see the limit section.**

### `132-P5` — HIT, and the sealed version understated it

Sealed: no open EPK schema. **Measured: no open EPK schema AND `PLUS picture licensing universal system`
→ 0 repositories.** 🥇 **PLUS is the international standard for embedding an image licence in the image,
it is the exact mechanism this plane's duty needs, and it has no code anywhere.** With pass 84's finding
that the IPTC Photo Metadata Standard has no code home either, **the two specifications that would carry
a performer's approval into the file have zero repositories between them.**

### `132-P6` — PARTIAL, and the MIT limb only closed because the formula was rewritten mid-pass

🟡 **MIT: exact on 5/5 — after restating `1,037 + bytelen(cp line) + 1`.** `exifr`'s −1 is explained by a
missing final LF (`tail -c1` → `.`), giving template remainders of 1,037 ×5 and 1,036 ×1.
🔴 **Apache-2.0: UNRESOLVED at n=2.** 11,358 B against base 11,311 leaves a 2-byte gap over a 44-byte
placeholder plus LF. **I did not tune the base to close it**, and the sealed claim said "exact on every
genuine grant", so the line is PARTIAL and not a hit.

### `132-P9` — HIT, with the function named before the search

Sealed function: *"writing a performer-approval or embargo state into a photograph's own metadata so it
travels with the file."* **Nothing performs it.** `iptc rights usage terms writer` 0 ·
`embargo metadata image writer` 0 · `xmp plus licensing consent` 0 · `image consent release management` 0.
The most-starred thing found is `exifr`, a general library that does not know what an approval is.
✅ **`131-R9` discharged: the falsifier named a capability, and no repository had it.**

### `132-P10` — HIT, 6 of 6, and it costs this pass a headline

**Every official host probed was rejected at the network layer** (`connect_rejected`, HTTP 403):
`sagaftra.org`, `planalto.gov.br`, `stj.jus.br`, `eur-lex.europa.eu`, **`iptc.org`** and
**`useplus.org`**. **`eur-lex` is the 41st consecutive pass of that debt.**

🥇🥇🥇 **And the last two are the sharp ones.** *I declared that PLUS and the IPTC Photo Metadata Standard
have no code, and I cannot reach either standards body to read what the standards actually say.* **The
ABSENCE of code is measured — `search/repositories` answered. The CONTENT of the two specifications is
UNREAD.** 🔴 **`132-G4`: nothing in this pass may be cited as a statement about what PLUS or the IPTC
Photo Metadata Standard require.** **`raw.githubusercontent.com` was the only remote host that served
anything this pass, and it served every licence file.**

## 🔴 Defects found in this pass's own instruments — fourteenth consecutive fleet pass

| # | Defect | Mechanism, and what it would have published |
|---|---|---|
| 1 | 🥇🥇🥇 **My negative control returned 4, not 0** | `zzzznonexistenttokenqqq` landed in **four other projects' own search-test fixtures** (`bm25-score-equivalence.test.ts`, `corpus-hybrid.test.ts`, `knowledge-plane.test.ts`, `tests/test_workflow.py`). A genuinely random token returns 0. **Caught by inspecting the control instead of trusting it.** 📌 **Fleet consequence: every `0` reported against a plausible-nonsense control has an unexamined floor of ~4 beneath it** |
| 2 | 🥇🥇 **My licence probe manufactured four phantom licences** | `curl` without `-f` writes the 404 body (`404: Not Found`, **14 B**) and `test -s` accepts it. Four repos whose `LICENSE` lives on `master` were scored as **14-byte licence files**. **Caught because 14 B is absurd for a licence — had the body been a plausible size, four fabricated rows would have shipped** |
| 3 | **`break 3` exited the outer loop** | The first `licence_bytes.sh` measured **1 repository of 12** and reported a clean single-row result. **A loop bug and a true zero look identical in the output** |
| 4 | **My Apache copyright grep matched BODY PROSE** | `/^\s*Copyright/i` hit *"copyright notice that is included in or attached to the work"*, yielding a 66-byte "holder line" and a **−19** delta. **Would have published a bogus Apache constant** |
| 5 | 🔴 **I wrote a CJK word into an English file** | `描述` reached `repos/trending.md` in a sentence about a movie-poster page. **Caught and corrected before commit** (`AP-5`, one language per artefact) |
| 6 | **I quoted percentages before checking whose they were** | The 50 %/75 % approval caps are **vendor glossary** figures (`imageapprovals.com`, `reelstorage.com`). **Published labelled as vendor-sourced; `Pattern P132-A` makes the quota a per-contract parameter rather than a constant.** 🔴 **Pass 131 made the identical mistake with a $250,000 reshoot figure. Second consecutive pass.** |
| 7 | **A SAG-AFTRA booklet with a 2026 header over 2020 body text** | Cited **with the defect attached** rather than dated to either year |

✅ **`verify_repos.sh` REUSED UNMODIFIED for the fifth consecutive pass** (`diff` vs `p131` empty).
Census **30/30 EXISTS**, cited **21/21 EXISTS**, negative control ABSENT and positive EXISTS on both runs.
**Table hygiene: 55 files, 13,938 data rows, 0 header-as-data, 0 empty rows** (pass 131: 13,805 — **+133**,
same committed predicate).

**Heading denominator, taken from the COMMITTED TREE at close** (globs `agents repos verticals intel
compose`, `--include='*.md'`, regex `^#{1,6} `): **6,022 total / 5,729 distinct.** Opening reading at the
seal commit `e2d4317` was **5,939 / 5,654**, which **reproduced pass 131's published close to the unit on
both counts** — so the delta is **+83 / +75**, and it is the first in this KB's history computed between
two readings that were each verified against the predecessor's own published figure. ✅ **Pass 131's
defect 6 is discharged in practice.**

## Pre-registered shelf for pass 133 — seven terms applied, two candidates struck

Every row probed **bare, hyphen-insensitive, word-bounded, plural/possessive**, on the **craft noun**, the
**duty noun** AND — new this pass — the **standard noun** (`132-G0`), with
`compose/predictions_*_scored.md` **excluded from the craft-noun denominator** (`132-G0b`).

| Candidate plane | Reading |
|---|---|
| 🥇🥇🥇 **assistant editing, conform & the EDL** | Carried from pass 131's shelf, where it was ⚠️ **BOUNDARY RISK**: `assistant editor` 0/2 · `EDL` 0/23 · `conform` 0/20 — **43 content lines, zero headings, the exact `131-G0b` signature.** 🔴 **Term 7 makes it worse, not better: the STANDARD nouns here are `EDL`, `AAF` and `OTIO`, and `OTIO` is a permissive, well-starred, Academy-governed standard that almost certainly sits in this KB's foundations already. FIND IT BEFORE SEALING.** ✅ Take it only after running term 7 on `EDL`/`AAF`/`OTIO` and diffing the MEMBERS of whatever neighbouring census owns them |
| 🥇 **music supervision & cue sheets** | 🥇🥇 **Promoted by this pass's own finding.** `132-R2` proved the KB has an **uncensused music limb inside its own industry** — 173 EPK repositories nobody has read. The cue sheet is the craft's per-use record and the duty (performing rights) was touched by pass 78 for *reporting*, not for *production*. 🔴 **Check `cue sheet`, `music supervisor`, `sync licence` on all seven terms, and expect pass 78 to own the duty noun** |
| ~~unit stills, publicity & the EPK~~ | ✅ **DONE — this pass** |
| ~~intimacy coordination & dialect coaching~~ | 🔴 **STRUCK** by pass 131 on the duty noun (`welfare` → pass 79) |
| ~~catering / casting / script supervision~~ | 🔴 **STRUCK** (passes 125, 131, and heavy census) |

**Pre-registered debt for pass 133, in priority order.**

1. 🥇🥇🥇 **Probe the STANDARD noun, not only the craft and duty nouns** — `132-G0`, the seventh term and
   the first found PRE-seal in six passes. **On this plane the craft read virgin, the duty read worked,
   and the standard (`IPTC`, 171 content lines) had been censused eleven weeks earlier by pass 84.**
   🔴 **Assume an eighth term exists, and the honest prior is that it is TEMPORAL** — terms 6 and 7 are
   both really about a predecessor's text rather than about the plane.
2. 🥇🥇🥇 **A negative control must be RANDOM, not plausible nonsense** — defect 1. `zzzz…`/`nonexistent`/
   `qqq` are what every engineer reaches for, so they live in other people's test corpora. **Generate the
   control; do not compose it.**
3. 🥇🥇🥇 **Gate every `curl` on `%{http_code}`** — defect 2. A 404 body is 14 bytes of plausible data and
   `test -s` cannot tell it from a file.
4. 🥇🥇 **The licence law, with the newline EXPLICIT:** `MIT = 1,037 + bytelen(copyright line, no LF) + 1`,
   **5/5 exact**, holder counted in **bytes** (`129-R2`, `Kovařík` = 44 B for 42 chars).
   🔴 **Apache-2.0 UNRESOLVED at n=2 (11,358 vs 11,311 + 45) and left that way.** **The Apache appendix
   names a third party or nobody — n=3 across two passes, zero name the owner.**
5. 🥇🥇 **`front_v1` replaces `badge_v1` for the repo-side case** — read the RATIO, not the prose.
   `stars ≥ 50 AND forks+issues == 0 AND stars/day ≥ 5`. **Zero engagement alone is NOT the signature.**
   🔴 **Never fetch the payload.**
6. 🥇 **Check WHO PAYS before counting a populous on-device result** — `132-R2`. A sibling vertical inside
   the same industry passes every other filter the shelf method owns.
7. **Grammatical capture has no word-boundary remedy.** `still` (adverb), `publicist` (Swift access
   modifier) and `sin embargo` ("however") are all `\b`-bounded, on-spelling and 100 % noise.
8. **Unusable-token list** carries forward (`MIT`, `AHA`, `c-stand`, `puppet`, `puppeteer`, `gaffer`,
   `generator`, `distro`, `photometric`, `light meter`, `lamp inventory`, `fotometria`, `squib`,
   `stunt coordinator`, `特技`, `efectos especiales`, `pyrotechnic`, `continuity`, `slate`, `credit`,
   `場記`, `script supervisor`, `"full shooting script"`, `"National Film Archive of India"`) **and gains
   from this pass:** **`unit stills`** / **`still`** (adverb; 363, 100 % capture), **`publicist`** (Swift
   access modifier; 123, 100 % capture), **`embargo`** (Spanish `sin embargo` = "however"),
   **`electronic press kit`** / **`EPK`** (173, all musicians — sibling vertical),
   **`key art`** (owned by pass 37; #1 result is a fake-word generator), **`肖像权`** (vocab dumps, EULAs,
   LDA corpora — *but it holds one genuine artefact, so read it to the bottom*), and
   **`zzzznonexistenttokenqqq`** (retired as a control: floor of 4).
9. **Noise series from the LOCAL counter: took `#238`–`#245` (Trends 449–456).** Local maximum re-read
   from the files at seal as **`#237`**. `rotation.json`'s `noise_series_by_industry.media` read **198**
   — **39 behind the files** — and is corrected to **245** at close.
   🔴 **The global `noise_series_next` belongs to other runners and was NOT touched.**
10. **`G66-7` execution debt: 36th consecutive pass.** 🔴 **Nothing deployed or run against a real system
    again.** 🥇 **But the cheapest discharge yet is sitting in `Pattern P132-B`: `repomonkey/PhotoScribe`
    (MIT, local models, pushed 2026-12-24) plus `Nordlien/PhotoTags-Synchronizer` is a two-repo pipeline
    that runs on a laptop with no API key.** **Run it on ten JPEGs and the debt is discharged.**
11. **Highest-value unread assets, in cost order:** `132-G4` (**PLUS and the IPTC Photo Metadata Standard
    — their absence as code is measured, their CONTENT is unread, and both hosts are network-blocked**);
    `132-G1` (the SAG-AFTRA still-photography clause in primary text — it would replace every
    vendor-sourced number in `intel/market.md`); `132-G2` (Germany's `Recht am eigenen Bild`, the only
    instrument measured that regulates DISSEMINATION rather than creation); `132-G3` (whether a film still
    is a separate copyright work in China or Japan — **UNREAD in both**).
12. 🔴 **`gh api repos/{owner}/{repo}` is HTTP 403 outside the session's authorised set** — new this pass.
    **The census ran entirely on `search/repositories` + `raw.githubusercontent.com` + `git ls-remote`.**
    **A successor that assumes the repository endpoint will lose its licence and engagement columns.**
