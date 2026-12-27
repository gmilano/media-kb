---
industry: media
region: Global
updated: 2026-12-27
---

# Sealed predictions — pass 183 (the ORG-AXIS plane)

> Committed **before the first web search of this pass**, in its own commit, per the convention this
> KB has kept since pass 98. Scoring rule (`176`–`182` scorecards): a prediction is **HIT only if
> every clause holds**; a clause that cannot be tested is scored **NOT RUN / unpaid**, never HIT and
> never vacuous-pass (`172-P2`, `177-P3`).

## Facts measured BEFORE the seal (zero network, ONE tree)

`177-R1` / `Pattern 527` are standing law: **a nomination's denominator is not a measurement.**
`Trend 883` sharpens it: both halves of a figure must come from the **same tree**. All four of pass
182's nominations were re-derived first, frozen in
`compose/code/p183-org-axis/{preseal.py,preseal.json}` inside this seal commit, so no population can
be re-chosen once a result is known.

- 🥇🥇🥇 **Nomination 2's test is VACUOUS BY CONSTRUCTION, and the pre-seal proves it with the
  nomination's own bar.** It asks for *"≥ 4 matcher strings absent from ≥ 10 % of the 721 committed
  bodies, and ≥ 1 absent from a majority."* Measured over the **752** bodies on disk: **15 of 15**
  strings tested are absent from ≥ 10 %, and **13 of 15** are absent from a **majority**. The bar is
  cleared **nearly 4x over before any work is done** — because *a licence-family matcher must be
  absent from every body that is not of that family.* `AFFERO` is absent from 97.9 % of the corpus;
  that is not a defect, it is arithmetic. ⚠️ **The population was the wrong one: the question is not
  absence from the CORPUS, it is absence from the bodies the matcher CLAIMS TO COVER.** Re-sealed
  below in that form. This is `181-D4`'s class again — *a rule measured on a population in which it
  cannot fail* — arriving this time in a **nomination**, not in a pattern.
- 🥇🥇🥇 **Nomination 1's denominators do not reproduce, and one is off by 53 %.** It prices the
  catalogue at *"3,344 distinct slugs carrying both a GitHub URL and a licence token, over 5,312 such
  rows."* Re-derived on one tree with the definition **printed in `preseal.py`**: **3,736** such slugs
  (**+392**) over **8,142** such table rows (**+2,830**, i.e. the stated figure is **65 %** of the
  measured one), out of **22,669** table rows and **4,430** distinct catalogued slugs. ⚠️ **I cannot
  reproduce 5,312 under any definition I can state, so I do not adopt it**; the bar below is priced on
  **my** printed definition and the divergence is published rather than reconciled. `177-R1`'s
  **tenth** reproduction.
- 🥇🥇 **The body corpus is 752, not 721, and the gap is exactly pass 182's own harvest.** Every
  nomination written in pass 182 quotes **721** — the count *before* that pass appended its **31**
  fetched bodies in the same commit range. `Pattern 521`'s form: **a pass measures its corpus, then
  grows it, then nominates against the pre-growth figure.** Drift **+31**, reconciled exactly.
- ✅ **The ORG axis list is PRE-COMMITTED, so "new to this KB" cannot be re-decided later.** 23
  organisations over four regions are frozen in `preseal.json`. Of them, **6 already appear as owners
  in the catalogue** — `bbc`, `ebu`, `guardian` (EMEA), `naver` (APAC), `estadao`, `globocom` (LATAM) —
  and **North America has none**, over a catalogue holding **3,397 distinct owners**.
- ✅ **Controls, PRINTED not asserted (`168-R1`).** Must-hit: **292** of 752 bodies carry the MIT
  permission opener. Must-miss: **454** carry neither MIT marker. Body sizes span **7 B – 155,036 B**,
  so any rule keyed on a byte window is being read against a corpus three orders of magnitude wide.
  Whitespace flattened before every match (`167-R5`); bodies read as **bytes** (`178-D1`); case probed
  as an explicit axis, never a glob (`48-L3`, `170-R9`) — and that axis alone moves `Copyright (c) `
  from 48.3 % absent to 41.9 %.

## Predictions

**`183-P1` — the ORG axis, run deliberately, as a METHOD and not an anecdote.** The 23 pre-committed
organisations, probed one by one. *Sealed: they yield **≥ 8 permissive repositories new to this KB**,
and the new-row rate is **≥ 3× the 6.25 %** the ranked batch returned at pass 182 (1 new of 16).*
Falsifier: **< 8**, which makes `org:globocom` a property of Globo rather than of the axis, and says so.
⚠️ **A 422 is not a zero (`168-R5`): the orgs that do not exist are printed by name.** ⚠️ Both halves
of the rate come from the **same tree** (`Trend 883`).

**`183-P2` — the matcher-string audit, RE-SPECIFIED because the nominated form cannot fail.** Each
literal string is scored only against the bodies it **claims to cover**, where membership is decided
by an independent structural test, never by the string itself. *Sealed: **≥ 2** strings are absent from
**≥ 10 %** of their own in-family population, and **≥ 1** is absent from a **majority** of it.*
Falsifier: **< 2**, which would mean this KB's matchers are sound and only its *populations* were
wrong. ⚠️ **Print the in-family population for every string, including the ones that pass** (`172-D2`).

**`183-P3` — Japan, probed in Japanese, a 43rd pass after the region was carried on English press.**
*Sealed: native-term probes (`字幕`, `放送`, `生成AI`, `報道`) return **> 0** in `search/repositories`,
and surface **≥ 2 permissive repositories new to this KB**.* Falsifier: **0**, which places the gap in
Japan's publishing culture rather than in the probe — **and would be the first honest basis for saying
so.** ⚠️ **Frontier check FIRST (`44-R1`): short CJK tokens are substrings of longer words, and there
is no word boundary to bind them with.**

**`183-P4` — the row layer, which is what the KB is for.** *Sealed: **≥ 5 agents** and **≥ 5
foundational repos** are added, every licence decided by **reading the file** and never a badge
(`Trend 863`, `165-R1`), every URL confirmed by a status line read **past the proxy's `CONNECT`**
(`181-R1`, `Pattern 533`), and the already-held rate published **whichever way it falls** (`175-R4`).*
Falsifier: fewer than 5 of either, **stated as a shortfall and never padded** — pass 182 missed this
clause at 3 agents and recorded it as missed.

**`183-P5` — the "stricter than the file" class, priced at the size this pass can actually pay.**
Nomination 3 asks for **≥ 3 instances over ≥ 40 bodies read**; that denominator is sealed as the
nomination's own and will be scored **NOT RUN** if fewer than 40 bodies are read, never quietly
rescaled. *Sealed, as the clause this pass commits to: over the bodies read this pass (**target ≥ 20**),
**≥ 1** published cell is found to be **STRICTER** than its file.* Falsifier: **0 over ≥ 20 bodies**,
which makes `grame-cncm/faust` an isolated transcription slip on this sample. ⚠️ **Never return after
the first grant (`173-R1`/`179-D5`), and never read a fork's notice as a statement about the fork
(`180-R8`, three instances).**

## Declared in advance

- **Channels:** `WebSearch` works; **`WebFetch` does not** (42 passes). `curl -sI | head -1` is
  unusable — the first line is the agent proxy's `CONNECT` (`181-R1`); **the second status line is the
  real one**. `gh api .../contents` is not a retrieval channel (`157-R3`, thirty-second pass).
  `gh api repos/{slug}` 403s for unattached repositories (`174-R3`, thirteenth).
- **`152-R0`:** this is an unattended pass. It may **BUILD** and may **not PUBLISH outward**. No
  maintainer, standards body, directory, foundry or regulator will be contacted.
- **Noise-series ids** will be published from `max(rotation.json field, local maximum READ IN THE
  FILES) + 1`. The field reads **198**; the files read **`#733`**. Publishing from the field alone
  would re-emit **535 ids already in use**. This pass therefore starts at **`#734`**.
- **Numbering, re-derived not assumed:** `Pattern` max **540** over 586 headings; `Trend` max **886**
  over 258 headings. This pass continues at `Pattern 541` and `Trend 887`.
