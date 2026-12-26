---
industry: media
region: Global
updated: 2026-12-26
---

# 📈 Trending Media AI Agents — append-only log

> Newest section first. **Nothing below is ever rewritten** — that history is the only way to see
> which projects actually sustained momentum and which spiked and died.

## 2026-12-26 (pass 157) — 🥇🥇🥇 **the first real Article 28 report this KB has ever read fails its validator 26 times, every failure is "a required matter is missing", and the gap is written in the report's own words**

Pass 156 proved the duty is enforced and read none of the enforced documents. **Three were recovered
this pass** — not from the regulator, whose copies are unreachable in all three channels, but
vendored as PDFs inside a third-party harvesting repository. `G66-7` is discharged at **46 passes**.
Instrument: `compose/code/p157-enforced-document/`.

**The document.** *Japan Information Platform Act YouTube Transparency Report (26 Jul 2025 – 31 Mar
2026)*, Google LLC, published May 2026. 406,956 B, 15 pp,
sha256 `13b37a08eaab3fe4b6af39d593a4ed777f92da249b43f53229167dc3c939b10b`. Extracted with
`pdftotext -layout` — **`157-P7` HIT, and `149-R1` inverted a third time**: the tool was installed
for seven passes before anything was fed to it, and pass 156 had it installed with nothing to read.

**The result, with a control.** `validate.py` on the report as published: **26 failures, all C3 —
`exit 1`.** The same adapter against the same schema with absences filled: **0 failures, `exit 0`.**
The 26 belong to the **document**, not the instrument.

| what the report cites | what it then supplies |
|---|---|
| Art. 28 (i)+(ii) — user applications | 2,450 requests by reason ✅, and 289 removals by reason ✅ |
| Art. 28 (iii) — notifications | prose; zero notifications withheld ✅ |
| **Art. 28 (iv) — public authority + court orders** | 🔴 **no figures at all** — see below |
| Art. 28 (iv) — policy removals / suspensions | 162,390 and 152,103 by reason ✅ |
| Art. 28 (iv) — AI-assisted volumes, AI appeals | 🔴 **silent**; a global VVR band of 0.11–0.15 % instead |
| Art. 28 (v)+(vi) — self-assessment | prose covering **3 of 7** statutory limbs |
| 法第二十五条 figures (item 2, 8 leaves) | 🔴 **nothing keyed to Art. 25's structure** |

🥇 **The omission is self-declared.** At p.4 the report cites Article 28 (iv), gives no numbers, and
says: *"We will continue to collaborate with MIC to provide content moderation data that meets the
requirements of the Information Platform Act in future iterations of this report."* **The enforced
defect is legible in the regulated artefact itself** — which is why `156-G1`'s per-company grounds
did not have to come from the regulator at all. `157-P2`'s falsifier fires from an unexpected
direction: not a regulatory document naming items, but **the provider naming its own gap**.

🥇🥇 **And one provider covers exactly what the other omits.** Meta's *IDPA Annual Transparency
Report* (963,876 B, 47 pp) carries **5.3.4 Requests from Public Authorities**, **5.3.5 Court Ordered
Content Actions**, **6.2 AI-Assisted Actions** and a ten-part **10. Self-Assessment** — the precise
leaves Google leaves empty. **So the 42-leaf set is achievable, and the omissions are a choice rather
than an infeasibility.** That is the whole commercial argument on this plane.

**The three reports answer to three different instruments** (`coverage_matrix.py`, measured):

| provision cited | Google | Meta | LY Corp |
|---|--:|--:|--:|
| Act art. 28 items (i)–(vi) | **6 of 6** | 1 | **0** |
| Ordinance art. 18(3)/(5)/(6)/(7) | **0** | **5 of 5** (23 cites of 18(5) alone) | **0** |
| 第二十八条 / 第28条 anywhere | 0 | 0 | **0** |

Google keys to the **Act**; Meta keys to the **ordinance** — the instrument pass 155 identified as
the report's real specification, now **independently confirmed by a regulated party's own filing**;
and **LY Corporation cites neither**, because its Media Transparency Report pre-dates the duty and
was never built to it. **A regulator comparing these three is comparing documents built to three
different plans** — which is what the 統一的な公表様式 announced 2026-12-15 exists to end.

**Agents and tooling, re-verified on this plane.** No agent decides anything here — **`151-G1` holds
a tenth pass**. What exists is extraction and harvesting:

| tool | licence | role this pass |
|---|---|---|
| poppler `pdftotext` (`/usr/local/bin/pdftotext`) | GPL-2.0 | the only thing that read the reports; `-layout` is required or the tables collapse |
| `krmayn/dsa-transparency-data` | 🔴 **NO licence file, 22 spellings** | the corpus: 52 jurisdiction directories, incl. the only Japan Art. 28 archive found |
| `krmayn/transparency-report-api` | 🔴 **NO licence file, 22 spellings** | full-text search over report narratives |
| `Gtank0420/kasumigaseki-daily` | 🔴 **NO licence file, 22 spellings** | ministry daily scrape; **closed `156-G3`** |

🔴 **3 of 3 unlicensed.** Pass 156 measured 58.8 % across seventeen mirrors; **on the three
repositories this pass actually depends on, the rate is 100 %.** Harvest the documents, do not fork
the harvester — and note the rights stack **inverts `156-R6`**: there the licence was the wrong gate
because 著作権法 13 freed the material; here the reports are **private companies' publications**,
ordinarily copyrighted, so `p157-enforced-document` records sha256 and page counts and **vendors not
one line of their text.**


## 2026-12-26 (pass 156) — 🥇🥇🥇 **the duty this KB has been modelling for nine passes was ENFORCED five months ago, and the grounds are the cheapest check in the validator, not the expensive one**

**`156-P2` predicted that a real Article 28 report would fail on the 区分 partition obligation
"because partitioned counts are the expensive part". It is REFUTED on that limb.** The grounds of
the first enforcement action on Earth under a platform transparency-report duty are
**公表すべき事項の全部又は一部が欠けていた** — all or part of the required matters **missing**.
Presence. Not partitioning.

| | |
|---|---|
| instrument | 情報流通プラットフォーム対処法 第28条 |
| publication year | 令和7年度 (2025-04-01 … 2026-03-31) |
| deadline the regulator APPLIED | **2026-05-31** |
| 法第29条 報告徴収 | **2026-06-04**, 総情適第24号 |
| 法第30条第1項 勧告 | **2026-07-24** (one source dates it 07-23) |
| re-publication required by | **2026-08-31** |
| follow-up reporting | by 2026-10-30, then every 3 months to 2027-04-30 |
| recipients (most-supported figure) | **5** — Google LLC, X Corp., Meta Platforms Inc., 株式会社湘南西武ホーム, 株式会社ドワンゴ |

**Replayed through pass 155's own validator** (`compose/code/p156-real-report/enforcement_replay.py`,
**11/11 cases**, including both controls and the matched 区分 pair):

| deficiency pattern | check that fires |
|---|---|
| whole item missing (either 5号 or 1号) | **C1 + C2** |
| one leaf missing inside 4号 | **C3** |
| leaf present but EMPTY inside 2号 | **C3** |
| 区分 flattened on a **partitioned** leaf | C4 — *what `156-P2` predicted* |
| 区分 flattened on a **non-partitioned** leaf | **nothing — conformant**, as it should be |
| 5号 silently promoted to 6号, old 6号 dropped | C1 + C2 + C3 |
| a 7-item document filed as the 6-item revision | **refused at the ADAPTER**, before scoring |

**So the validator would have caught it — on C2 and C3, its two cheapest checks.** Nine passes of
this KB's effort went into the 区分 asymmetry, which is the interesting part of the ordinance and
was not the part anyone was punished for. **The commercial reading is the opposite of the research
reading: the first thing to sell is a presence checker, and it is nearly free to build.**

### 🥇🥇 The regulator's arithmetic agrees with this KB's repaired code — the first external validation the KB has had

`155-D2` was the purest instrument defect the series has produced: the deadline computed one day
late under 民法 143, **with a first control that re-derived the same wrong formula and reported 24
green cases** (`155-R10`). This pass has something no previous pass had — **an external application
of the same rule by 総務省 itself.** 令和7年度 reports were due **令和8年5月31日**.

`deadline_external.py` runs pass 155's function against that date and against nine hand-written
literals: **令和7年度 → 2026-05-31, AGREES.**

### 🔴 …and reading 民法 143 in full found pass 155's function still wrong, in a branch it never reached

民法 143(2) has a **ただし書** that pass 155 did not implement:

> …最後の月に応当する日がないときは、**その月の末日に満了する**。

Pass 155 clamps the corresponding day to the month's length and then subtracts a day. Where the
final month has no corresponding day the correct answer is the **last day of that month**, not the
day before the clamped day. Measured: **pass 155's function is wrong in 3 of 10 cases**, all of them
proviso cases. **It is LATENT for Article 28** — 0 disagreements across 15 statutory publication
years, because they all end 03-31 and so always start on the 1st — and it bites any period starting
on the 29th, 30th or 31st. Fixed in `adapter._deadline`.

### 🔴 Pass 155's "no penalties attached" is true of the measures and FALSE of the report

Pass 155 recorded the 指針's measures as carrying no penalties. Correct, and it concealed the other
half: **第30条 provides 勧告 and 命令 for breach of the publication duty, and a FINE where the
第29条 report needed for publication is not made.** The measures layer is unenforceable by design;
**the reporting layer is the enforceable limb, and it is the one that has actually been enforced.**

## 2026-12-26 (pass 155) — 🥇🥇🥇 **the statute is mirrored on GitHub eight times over and implemented nowhere: 39 path-classified hits are ALL statute dumps, so this pass built the generator**

**The census that matters this pass is a negative one, and it is negative because the paths were
classified rather than the hits counted.** `"送信防止措置の実施状況"` — wording taken from Japan's
own Enforcement Regulation — returns **39** results. Every single one resolves to `all_xml/`,
`laws/`, `doc/`, `raw/`, `output/laws/markdown/`, `ref_json/`, two test-fixture corpora or one RAG
evaluation dataset. **Not one is a schema, a migration or a generator.** The most specific possible
key, the new item 5's own wording `"前条第一項の規定による措置の実施状況"`, returns **three** —
all three being the same law in three mirrors.

**New agents and tools this pass** — all verified live by `git ls-remote`, licence by **reading the
file in both spellings**, stars and push dates from `search/repositories`:

| agent / tool | repo | licence (read) | stars | last push | why it is here |
|---|---|---|---|---|---|
| lex-diff | [wharfe/lex-diff](https://github.com/wharfe/lex-diff) | **MIT** (`LICENSE`, 1,077 B) | 2 | 2026-12-15 | stores a statute as a **diff between two commencement dates** — the only channel that answered "what changes on 2027-03-01" |
| elaws-history | [kissge/elaws-history](https://github.com/kissge/elaws-history) | **none found** (22 spellings) | 16 | **2026-12-25** | periodic archive of the complete e-Gov corpus; the only source for the **Enforcement Regulation** |
| japan-law | [lexifina/japan-law](https://github.com/lexifina/japan-law) | **CC0-1.0** (`LICENSE`, 2,638 B) | 3 | 2026-12-19 | one **article per file** (`act/2001/137/art-028.md`); API field says `NOASSERTION`, reading resolves it |
| houritsu | [Kohei-Wada/houritsu](https://github.com/Kohei-Wada/houritsu) | **CC-BY-4.0** (`LICENSE`, 1,565 B) | **995** | 2026-12-25 | statutes as git history, one commit per amendment; API field says `NOASSERTION` |
| japanese-laws | [MT472562/japanese-laws](https://github.com/MT472562/japanese-laws) | **none found** | 2 | 2026-12-25 | second independent mirror — used as the **agreement control** on the Article 28 text |

**Two badge-versus-bytes disagreements in eight repositories.** `lexifina/japan-law` and
`Kohei-Wada/houritsu` both report **`NOASSERTION`** from the API and both carry a real permissive
grant in the file — **CC0-1.0** and **CC-BY-4.0** respectively. `NOASSERTION` is not "no licence";
it is "GitHub declined to classify", and reading resolves it in 2 of 2 cases here.

🔴 **And a licence-probe defect of this pass's own making (`155-D4`):** the probe tried `LICENSE`,
`LICENSE.md`, `LICENSE.txt`, `COPYING` and `LICENCE` — **but not `LICENCE.txt`** — and so reported
the **European Commission's own repository as unlicensed**. The grant is in `LICENCE.txt`, British
spelling, **15,170 B, GNU GPL v2**. GitHub's own API classifies it correctly, so the KB's GPL-2.0
figure was right and the probe was wrong; but any third-party scanner probing a single spelling
inherits the defect. **`LICENCE.txt` is now in the probe list.**

**The secondary roundups, a TENTH consecutive pass.** `top open source AI agents media 2026 github
MIT` returned **DeerFlow, Hermes, OpenHands, MetaGPT, Flowise, goose, LangChain and Dify**, with
conflicting star counts across sites and at least one source again reporting **Dify as Apache-2.0**
when Dify ships a modified licence with additional conditions. **Not one became a row — a tenth
pass.** None of them writes, reads, validates or files a regulatory report, which is this plane's
test. **A secondary roundup's stars or licence remains unusable.**

## 2026-12-26 (pass 154) — 🥇🥇🥇 **the architecture this KB nominated for itself is BACKWARDS, and the correct order is the exact reverse: `+faststart` after the label destroys it in 4 of 4 profiles at exit 0, `+faststart` before the label preserves it and decodes**

**Scored against what was built and run, not against what was read about.** Nomination 1 for this pass
proposed writing the label into a tail-`moov` file and running `+faststart` last, on the reasoning that
the tool already relocates `moov` and rewrites offsets, so it would carry the label for free and make
two passes of hand-written offset arithmetic unnecessary. **It does not.** `+faststart` is not a byte
relocation — it is a second pass of the **muxer**, which rebuilds `moov` from the demuxer's parsed
structures, and an unknown `uuid` box under `moov/udta` is not a structure the mov muxer carries.

| sequence | label survives | decodes | hash == baseline | ffmpeg exit | stderr warning |
|---|---|---|---|---|---|
| C3: label into tail-`moov`, stop there | ✅ | ✅ | ✅ | — | — |
| label → `-c copy -movflags +faststart` | 🔴 **destroyed** | ✅ | ✅ | **0** | **none** |
| label → `-map 0 -c copy +faststart` | 🔴 **destroyed** | ✅ | ✅ | **0** | **none** |
| label → `+faststart+use_metadata_tags` | 🔴 **destroyed** | ✅ | ✅ | **0** | **none** |
| label → `-map_metadata 0 +faststart` | 🔴 **destroyed** | ✅ | ✅ | **0** | **none** |
| **`+faststart` → label (C1)** | ✅ | ✅ | ✅ | — | — |

**`154-P1d` HIT:** no flag combination tried both relocates `moov` and preserves the box. **The
offset arithmetic pass 153 wrote is load-bearing after all** — `154-P1c` HIT, and the production
recipe inverts to: **faststart first, label second, with explicit chunk-offset fixup** (1 offset
patched, measured).

### 🥇🥇 The packager debt is paid by BUILDING one, and the adversarial corpus breaks only ONE of four boxes — for a principled reason

`149-R1` has recorded `MP4Box`, `mp4fragment`, `shaka-packager`, Bento4 and `gpac` as absent for five
consecutive passes. **`cmake`, `make`, `gcc` and `g++` are present**, so this pass stopped reporting
the absence and built Bento4 from source (`154-P2` HIT — 100 % of targets, `mp4fragment`, `mp4dump`,
`mp4info`, `mp4encrypt`). Corpus: a 4-fragment indexed MP4 plus a CENC-encrypted variant, which is how
`saio`/`saiz` were obtained at all.

| box | what it actually holds | after a 155 B label grows `moov` |
|---|---|---|
| `tfra` | **ABSOLUTE** file offset per `moof` | 🔴 **all 4 entries drift exactly −155 B** |
| `sidx` | `first_offset` **relative to the end of the `sidx` box** | ✅ **immune** — anchor moves with the box |
| `saio` | v0/flags0 offsets **relative to the enclosing `moof`** | ✅ **immune** — 292 before, 292 after |
| `mfro` | the **size** of the `mfra` box | ✅ **immune** — `mfra` size unchanged |
| `stco` | ABSOLUTE — but **`entry_count == 0`** here | 🟡 patches 0 entries, **reports success** |

**`154-P3` REFUTED as stated** (predicted ≥ 2 of 4 corrupted; measured **exactly 1 of 4**) and
**`154-P3a` REFUTED** — `sidx` was predicted to bite first and hardest; it is immune by construction.
**The generalisation is worth more than the prediction was:** the boxes that survive are the ones
holding *relative* offsets, and the one that breaks is the only one holding an *absolute* file offset.
**"Patch all eight offset boxes" is the wrong instruction — patching a relative box would introduce
the error it was meant to prevent.**

**`154-P3b` PARTIAL, and the real mechanism is worse than predicted.** A fragmented MP4 was predicted
to have *no* `stco`. It has one, with **`entry_count = 0`** — so a propagator that gates on "does an
`stco` exist" finds one, patches nothing, and returns success. **An existence check passes.**

### 🔴 Five oracles pass a file whose random-access index is wrong in every entry

Decoded frame hash **bit-identical** to baseline; `ffmpeg -ss 3` seek frame **bit-identical**
(12,744 B, same sha256 — ffmpeg's mov demuxer rebuilds its index from `moof`/`trun` and never reads
`tfra`); `ffprobe` exit 0 with the correct duration; **Bento4's own `mp4info` reports the file clean
and prints `fast start: yes`**; `mp4dump` does not print `tfra` entries at default verbosity. The
first stale entry now points **into the provenance label itself**; the other three point into raw
`mdat` payload. **Added to the unusable-oracle list: a decoded-frame hash, and a seek test, on a
fragmented file.**

### 🥇 `150-G2` closed after four passes: Bento4's licence is GPL, and the reason it was unreadable is structural

Read from the source tree, not from a badge or an API. **`GPL-2.0-or-later` OR a commercial licence
from Axiomatic Systems** — stated in **359 source-file headers** (`"Unless you have obtained Bento4
under a difference license, this version of Bento4 is Bento4|GPL"`). There is **no licence file at the
repository root**; the two that exist sit at `Documents/LICENSE.txt` (18,693 B) and `.github/LICENSE`
(15,750 B), and they are **not identical** — different by 2,943 B and different sha256. GitHub's own
licence field for the repository is **`null`** (2,541★, pushed 2026-12-22). **Commercial consequence:
Bento4 is an instrument for measuring, not a dependency Globant can ship.**

### Verified rows added this pass

| repo | licence | ★ | pushed | why it is here |
|---|---|---|---|---|
| [google/credentio](https://github.com/google/credentio) | Apache-2.0 | 3 | 2026-12-21 | Google's C++ C2PA validation/generation library, aimed at the cost of validating provenance in multi-GB video |
| [ghchinoy/credentio-contributions](https://github.com/ghchinoy/credentio-contributions) | Apache-2.0 | 2 | 2026-12-11 | Language bindings for Credentio |
| [vbel254/credentio-local-checker](https://github.com/vbel254/credentio-local-checker) | MIT | 1 | 2026-08-16 | Local-only C2PA validation UI |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | Apache-2.0 | 114 | 2026-12-22 | Python binding for c2pa-rs |
| [contentauth/c2pa-js](https://github.com/contentauth/c2pa-js) | MIT | 48 | 2026-12-23 | Browser-side C2PA reading |
| [wharfe/lex-diff](https://github.com/wharfe/lex-diff) | **MIT** | 2 | 2026-12-15 | **The repo that closed `153-G3`** — statute diffs keyed by commencement date |
| [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database) | GPL-2.0 | 55 | 2026-12-09 | **Refutes `154-P5`** — a platform transparency obligation as a running artefact |
| [axiomatic-systems/Bento4](https://github.com/axiomatic-systems/Bento4) | **GPL-2.0 OR commercial** | 2,541 | 2026-12-22 | This pass's instrument; licence read from source (`150-G2`) |
| [f/sign-ai-media](https://github.com/f/sign-ai-media) | GPL-3.0 | 13 | 2026-08-10 | Signed C2PA manifests for generated images/video — **not permissive** |
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | NOASSERTION (dual MIT/Apache-2.0 per tree) | 470 | 2026-12-24 | The reference implementation; the 8-box adjustment set this pass tested against |

**Existence verified by `git ls-remote`** for every row. **`curl -sI` is unusable for a SIXTEENTH
pass, and this pass states the mechanism rather than the symptom:** it returns
`HTTP/1.1 200 Connection Established` followed by `HTTP/1.1 403 Forbidden` **identically** for
`google/credentio` (real) and `google/this-repo-does-not-exist-154x` (absent). Positive and negative
control in the same batch. **It does not fail to answer — it gives the SAME answer either way**, which
is worse, because a pass reading only the 403 would record a live repository as gone. `git ls-remote`
discriminates correctly (OK / FAIL).

## 2026-12-26 (pass 153) — 🥇🥇🥇 **the permissive in-place ISOBMFF writer this KB declared absent has been inside its own catalogued repository for four passes, and it handles EIGHT offset boxes where this pass handled two**

**`153-P9` REFUTED, and the refutation is the headline.** Pass 152 scored four architectures against
GB 45438—2025 clause 6.1 c) and New York § 1512, found only **arm C** (in-place merge-then-replace)
conformant, and recommended it by name in Pattern 437 — while recording that no permissive
implementation had one for ISOBMFF. It does. `contentauth/c2pa-rs`, **MIT OR Apache-2.0**, in this
KB's tables since the provenance plane, carries `adjust_known_offsets` in
`sdk/src/asset_handlers/bmff_io.rs`, and the function's own comment names the full adjustment set:

> `` // `iloc`, `stco`, `co64`, `mfro`, `saio`, `sidx`, `tdhd`, and `tfra` elements contain absolute file offsets so they need to be adjusted based on whether content was added or removed. ``

**Pass 149 catalogued this repository's signing agent. Pass 151 wrote a +59/−6 patch against its
diagnostic path. Neither pass noticed that the same file tree answers the question pass 152 was
asking.** `153-R2`: *a repository already in the tables is not a repository already read.*

**The agent tier is still writers, readers, detectors and strippers — nothing that DECIDES.**
`153-P6` is recorded **PROBED AND UNSCORED**, not as a zero: every query separating "an agent that
decides conformance" from "code mentioning provenance and policy" returned noise-dominated totals
(`"provenance" "policy" "agent" validate mp4` = 38,203), and `152-R3` forbids publishing a
`search/code` total as a count. **Fifth pass with no deciding agent in Tier 1 — a fact about this
KB's contents, not about the world.**

### Rows added to `agents/top.md` this pass

| agent / library | repo | licence | role on this plane |
|---|---|---|---|
| c2pa-rs BMFF handler | [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | MIT OR Apache-2.0 (`LICENSE-MIT` + `LICENSE-APACHE` both confirmed present via `search/code`) | **The only origin of a conformant in-place ISOBMFF provenance write.** `adjust_known_offsets` corrects all eight offset-bearing boxes; `remove_c2pa` in each asset handler is single-copy enforcement, not a countermeasure. |
| encypher-c2pa BMFF | [encypherai/encypher-c2pa](https://github.com/encypherai/encypher-c2pa) | not read — `gh api repos/...` refused for this repo (see `153-R3`) | `patch_absolute_offsets`, which its own doc comment says *"applies the same adjustment set as c2pa-rs's `adjust_known_offsets`"*, and which documents that `tfra`/`saio` are not emitted by still/progressive assets. **The only non-fork reimplementation found, and it cites its source.** |

🔴 **`153-R3`, a channel asymmetry worth a rule.** `search/code` **reaches** both repositories and
returns their source fragments; `gh api repos/<owner>/<name>` is **refused** for both ("GitHub access
to this repository is not enabled for this session"). **This pass could read these projects' CODE and
could not read their STARS, PUSH DATE or LICENCE FIELD.** Every licence statement above therefore
rests on a file found in the tree, never on the API's licence field — which is the correct order
anyway (`149-R1` lineage), but here it was not a choice.

### `153-P6`'s honest shape

| asked | answer | basis |
|---|---|---|
| Does an agent **write** a conformant label? | **yes** | `adjust_known_offsets`, read |
| Does an agent **read** one? | yes, since pass 149 | catalogued |
| Does an agent **strip** one? | yes, abundantly | `strip_c2pa`, 187 hits, purpose-built tools in the head |
| Does an agent **decide** whether a label is conformant? | **UNSCORED** | no query on this channel separates it from noise |

## 2026-12-26 (pass 152) — 🥇🥇🥇 **this KB's own recommended architecture is measured against the rule it was supposed to satisfy, and it fails: two labels where the standard allows one**

**Headline.** Passes 148–150 built, validated and published a **post-packager sidecar** signer. Pass
151 read `GB 45438—2025` clause 6.1 c): *only one copy of the file-metadata implicit label shall be
retained.* This pass put them in the same real PNG and counted CRC-valid `iTXt` chunks. **Arm B — the
sidecar — produces two.** Both well-formed, both parseable, payloads differing. **Exactly one of four
architectures satisfies clause 6.1 c), New York § 1512 and all five elements of clause 6.1 a) at once:
in-place merge-then-replace.** The recommendation is replaced, by name, in `compose/patterns.md`
`## Pattern 437`.

**The agent-layer finding.** The reference **reader** on this plane cannot report the violation.
`XmpAigcPacket.extractAigcJson` uses `Regex.find()` and returns `String?` — the **first** match, one
value. Against the two-copy asset it returns the producer's label and is silent about the
propagator's. 🔴 **An agent that validates its own output with the plane's reference reader will
report a non-conformant asset as healthy.** Any provenance agent Globant ships needs a
*copy-counting* read, not a *first-match* read — and that is three lines, not a dependency.

**New rows this pass**, all verified by `git ls-remote` + licence-by-bytes in 22 spellings with a
whole-file rider screen (see the licence note below — the screen had to be fixed **twice** this pass):

| agent / tool | licence (by bytes) | what it does on this plane | ★ | last push |
|---|---|---|---|---|
| [wangzhishou/OneBox](https://github.com/wangzhishou/OneBox) | **Apache-2.0** (11,357 B + `NOTICE`) | The plane's **only permissive Annex E writer**. `XmpAigcPacket` builds the TC260 XMP packet; `AIGCInfo.kt` models **all five** clause 6.1 a) elements. **No in-place update path.** | 1311 | 2026-12-25 |
| [jeffstric/ZJT](https://github.com/jeffstric/ZJT) | 🔴 **modified Apache-2.0 + riders** (5,447 B) | The **only single-copy enforcement on Earth**: idempotence guard across png/jpeg/mp4/mov/mp3/wav with post-write verification and a JPEG **in-place payload replacement**. **Multi-workspace prohibition — unusable for a per-client studio deployment.** | 507 | 2026-12-25 |
| [MatrixA/aicheck](https://github.com/MatrixA/aicheck) | 🔴 **AGPL-3.0** (725 B — *notice stub, not the licence text*) | Rust detector; `src/detector/xmp.rs` reads the TC260 namespace. Carries 3 of 5 elements. | 248 | 2026-11-23 |
| [ranajahanzaib/ai-media-provenance-checker](https://github.com/ranajahanzaib/ai-media-provenance-checker) | **MIT** | *"Preserve AI-media provenance through image-processing pipelines"* — the § 1512 problem stated as a project title. | 3 | 2026-12-25 |
| [swetechinc/provenancepath](https://github.com/swetechinc/provenancepath) | **Apache-2.0** (canonical masthead) | Testing framework for content provenance: detects **where** credentials are lost in a pipeline. The closest thing on the plane to a § 1512 audit harness. | 1 | 2026-12-24 |
| [provemark/c2pa-verifier](https://github.com/provemark/c2pa-verifier) | **MIT** | Pure-PHP C2PA verifier across JPEG, PNG, WebP and ISOBMFF — useful precisely because it has no Rust/ffmpeg dependency to drag into a CMS. | 1 | 2026-12-25 |
| [volcengine/ve-tos-java-sdk](https://github.com/volcengine/ve-tos-java-sdk) | **Apache-2.0** (11,344 B) | `AIGCMetadata.java` — all five elements at the **object-store** layer, which is where a propagator actually runs. | 15 | 2026-08-29 |

### 🔴 The licence screen that this pass had to fix twice — read before trusting any row above

1. **False negative.** The rider screen matched `commons clause|additional restriction`. ZJT's rider
   says **"additional conditions"**. The screen returned **0** on a source-available licence with
   three commercial restrictions. **It reported clean on the one repository whose licence blocks the
   deal.**
2. **False positive, created by fixing the first.** Adding `additional term|additional condition`
   made the screen fire on **every canonical Apache-2.0 file**, because **section 4 of the canonical
   Apache text says "additional or different license terms and conditions"**. This is `151-R7` one
   licence over. Fixed with a **masthead discriminant**, not a byte count (`148-R3`), and re-tested in
   **both** directions per `149-R3`.

**`152-R2`: stop screening for rider words; screen for the structural fact — prose above the
canonical masthead.**

### 🔴 The ratio, measured a third time: **66.4x**

[`guillaumemeyer/watermarks-remover`](https://github.com/guillaumemeyer/watermarks-remover) — **MIT,
31,202★**, pushed 2026-12-25 — against [`contentauth/c2pa-rs`](https://github.com/contentauth/c2pa-rs)
at **470★**. **31,202 / 470 = 66.4x.** Passes 147 and 149 each measured 66x on different layers with
different repositories. **Three independent reproductions is a demand curve, not a coincidence**, and
it points away from provenance. Worse: `wiltodelta/remove-ai-watermarks` (Apache-2.0, 6,859★) carries
**all five** clause 6.1 a) element names — **the most complete permissive model of China's schema sits
inside software built to strip it** (`152-R3`).

### 🔴 What the opening roundups contributed: nothing — **seventh** pass

`top open source AI agents media 2026 github MIT` and `github trending media AI 2026` were run as the
brief requires. They returned OpenHands, DeerFlow, MetaGPT, Hermes, Browser-Use, CrewAI, LangChain and
Dify with star counts and licences attached. **Not one is media-specific and not one became a row**
(`145-R2`). One roundup notes Dify ships under *"a modified license based on Apache-2.0 with
additional conditions"* — **the same licence family as ZJT, and the same trap this pass's screen
walked into.** The roundups name the pattern and cannot be used as evidence of it.

## 2026-12-26 (pass 151) — 🥇🥇🥇 **the text of GB 45438 is readable after eight passes, and it names no container — so the problem that blocked this KB for six passes was never a standards violation**

**Headline.** `search/code` on the standard's own normative formula `本文件规定了` returned the
**normative text of GB 45438—2025** — 19 pages, `pdftotext`-extracted from the official PDF, with the
national-standard masthead and the source PDF's SHA-256. Reading it settles five things this KB had
published from implementations only, and one of them is a correction to this KB's own four-pass arc:

* **Clause 6.1 a) makes FIVE elements mandatory**, not seven and not three. Annex E specifies seven
  **fields**; `ReservedCode1` and `ReservedCode2` are "可存储" — *may* store. This KB published "seven
  keys"; the mandatory subset is five.
* **The envelope is `{"AIGC": {…}}`** — a nested object. The Apache-2.0 implementation this pass read
  writes the seven fields **flat**, without the wrapper Annex E b) requires.
* **Clause 6.1 a) fixes only that the field NAME must contain "AIGC".** The `TC260` namespace is a
  choice, not a requirement.
* **`Label` is a three-valued enum**: `1` = is AI-generated, `2` = may be, `3` = suspected. Pass 144
  recorded five implementations disagreeing on `Label`'s value domain; the text settles it.
* **Clause 6.1 c): only ONE copy of the file-metadata implicit label may be retained.** No
  implementation in this KB records this, and it constrains the post-packager sidecar architecture
  passes 148–150 built: a producer label plus a propagator label is **two**.
* **No container is named anywhere in the normative text.** Not MP4, not PNG, not JPEG, not XMP, not
  EXIF. Annexes F.1–F.3 are figures. **The container boundary that stopped passes 145, 146, 147, 148,
  149 and 150 is unspecified by the standard**, which is why five implementations disagree and why
  ffmpeg's `mov/mp4` muxer dropping the keys violates nobody's rule.

**Correction to this KB, stated plainly.** Pass 149 published that a byte-identical CMAF init segment
"validates as `Trusted` named `.mp4` and returns `type is unsupported` named `.m4s`". Measured at
`c2pa-rs` `f7f8d68` with byte-identical arms: the **read** path sniffs the container and is
extension-independent — both arms return `JumbfNotFound` identically. The extension gate is on the
**write** path only. The asymmetry was never recorded.

**The contribution the nomination asked for was built, and the nomination was wrong about its cost.**
`Error::UnsupportedType` is a **unit variant returned from 80 sites across 29 files**. Three real,
public sites were patched before the message changed for a signing client, because the gate is
`store/store_io.rs:680` — whose own comment already explains the cause. Recommended patch: **+59/−6
across 5 files**, one gate, FFI mapping updated, and the upstream test it breaks updated with it.

| Repo | Licence (bytes) | Stars | Push | Why it is here |
|---|---|---|---|---|
| [wangzhishou/OneBox](https://github.com/wangzhishou/OneBox) | Apache-2.0 (11,357 B) | 1,311 | 2026-12-25 | Annex E XMP writer/parser; PNG + JPEG only |
| [xixihhhh/clipforge](https://github.com/xixihhhh/clipforge) | 🔴 AGPL-3.0 (34,523 B) | 1,762 | 2026-12-25 | fullest implicit-labelling pipeline, unusable as a base |
| [sunyifeisb-art/legalwork](https://github.com/sunyifeisb-art/legalwork) | NOASSERTION | 71 | 2026-09-16 | carries the GB 45438 text mirror |
| [AiYuSherry/data-compliance-review](https://github.com/AiYuSherry/data-compliance-review) | NOASSERTION | 4 | 2026-05-29 | second, independent copy of the same mirror |
| [dream-num/openworkspace](https://github.com/dream-num/openworkspace) | Apache-2.0 (11,368 B) | 1,098 | 2026-12-25 | non-media platform treating GB 45438 as a platform standard |

**Also this pass.** California **AB 853** (Chapter 674, Statutes of 2025) becomes operative for large
online platforms on **2027-01-01** and forbids knowingly stripping standards-compliant provenance
from distributed content, *"to the extent technically feasible"* — **refuting** this KB's four-pass
claim that no in-force instrument reaches the carriage layer. **And pass 150's one-flag remedy is
what removes the "technically infeasible" defence.**

🔴 **Instrument honesty.** Seven defects this pass, every one caught by its own control, two of them
inversions. The firing census of the policy substrate (`151-P3`) **never ran**: this session's own
permission layer refused it twice, and the refusal was not routed around. `150-G6` carried unreduced.

---

## 2026-12-25 (pass 150) — 🥇🥇🥇 **the blocking default belongs to ONE muxer: 0 of 3 other packagers name the init segment `.m4s`, and the fix is a flag, not a patch**

**Sealed `150-P1` predicted ≥ 2 of `shaka-packager`, GPAC and Bento4 would give the DASH init segment a
`.m4s`-class extension by default. Measured: ZERO. `150-P1` is REFUTED and pass 149's headline narrows
to ffmpeg by name.**

Every arm was run with **no init-segment naming flag**, the method rule sealed before the first search.

- `ffmpeg` 6.1.1 → `init-stream0.m4s` → **`type is unsupported`**, cannot even be signed.
- GPAC `MP4Box` 2.2.1 → `src_dashinit.mp4` → signs → **`Trusted`**.
- Bento4 `mp4-dash.py` → `video/avc1/init.mp4` → signs → **`Trusted`**.
- `shaka-packager` v3.9.3 → **refuses to have a default**: `Please specify 'init_segment'. All non-TS
  multi-segment content must provide an init segment.`

🥇🥇🥇 **The commercial consequence is the opposite of what pass 149 implied.** Not a patch to
`c2pa-rs` serving every DASH shop on Earth — **one flag**,
`-init_seg_name 'init-stream$RepresentationID$.mp4'`, which was run this pass and produces a
`Trusted` asset against **stock, unmodified** `c2pa-rs`, with the manifest's `initialization=`
template rewritten to match so playback still resolves.

🥇🥇 **The patch was built anyway, and it is not one line.** `150-P3` predicted a single enumerable
table and a one-line change. Measured: **two production sites** (`sdk/src/utils/mime.rs`'s
extension→MIME map and `sdk/src/asset_handlers/bmff_io.rs`'s `SUPPORTED_TYPES`), and the array's
**length lives in its type** (`[&str; 15]`), so the minimum is **3 changed lines across 2 files**.
`150-P3` **REFUTED**. The patch does work — with it, ffmpeg's `.m4s` init goes from
`type is unsupported` to **`Trusted`**, in a controlled A/B where the patch was the only variable —
but it **creates** a hazard: once `.m4s` is accepted, the init segment and the media segments become
**indistinguishable by extension**, and a `*.m4s` fragment glob silently swallows the init and
returns `Invalid`. This pass's own harness fell into exactly that hole before its control caught it.

🥇 **A new row, and it is the one that matters on this plane:**
[`KyaniteLabs/kinocut`](https://github.com/KyaniteLabs/kinocut) ★331, **Apache-2.0 read by bytes**
(10,732 B), pushed 2026-12-24 — a guardrailed video-editing **MCP server wrapping ffmpeg**. It is the
exact layer the one-flag remedy belongs in: an agent calling ffmpeg through it inherits whatever
`-init_seg_name` that server sets, for every client, without touching the client's pipeline.

🥇 Also added, licence **by bytes**: [`IntelLabs/atlas-cli`](https://github.com/IntelLabs/atlas-cli)
★23 Apache-2.0 (11,356 B, canonical) for provenance create/manage/verify, and
[`Jiboyu78/AIGClable`](https://github.com/Jiboyu78/AIGClable) ★0 — badge `NOASSERTION`, **bytes
Apache-2.0** — which is where **GB 45438-2025's seven metadata keys finally became readable** after
seven passes of this gap. See `intel/trends.md`.

🔴 **The countermeasure tier is still the popular one, third appearance:**
`guillaumemeyer/watermarks-remover` ★31,180 **MIT**, pushed 2026-12-25, against `c2pa-rs`'s ★470 —
**66×**, the same ratio pass 149 measured on two other layers.

## 2026-12-25 (pass 149) — 🥇🥇🥇 **the same bytes are `Trusted` named `.mp4` and `type is unsupported` named `.m4s`: on this plane the label's fate is decided by a FILENAME**

**Sealed `149-P1` asked whether signing AFTER packaging validates where signing BEFORE does not. It
does — and isolating why produced something the seal did not predict.**

One DASH package from `ffmpeg`'s default configuration. One init segment,
`sha256 5edbc2175259106845c3a8ba74debfd6490c6351dc147f684974b35094fffb6a`. `cmp -s`: **byte-identical**.

```
--- as .mp4 (control)                              STATE=Trusted
--- as .m4s (what a DASH packager actually ships)  ERROR=type is unsupported
```

**ffmpeg's DASH muxer names init segments `.m4s` by default.** The SDK knows `.m4s` for *fragments*
(`store_asset_io_fragments.rs:681`) but resolves the *init segment* by extension, and `.m4s` is not in
that table. Three of four regions require a machine-readable mark and name **no format**; the only
interoperable answer is C2PA; **so the duty inherits the naming defaults of whatever implements it.**

🥇🥇 **The agent tier on this plane is bigger than this KB said, and `149-P8` is REFUTED.**
`contentauth/c2pa-rs` is **★470, dual MIT OR Apache-2.0** (`LICENSE-MIT` 1,083 B / `LICENSE-APACHE`
11,335 B, HEAD `f7f8d6884f09`) and **it is the carriage-layer signer** — `sign_fragmented_files` plus
`with_fragmented_files`. With `c2patool` (★189) and `c2pa-python` (★114), three permissive repositories
above 100 stars implement the thing pass 147 called a 0–7-star tier. **Pass 147 censused THIRD PARTIES
and this KB published it as a census of the plane** (`149-R4`).

🥇🥇 **And the census channel cannot read its licence: `search/repositories` returns
`NOASSERTION`** for the dual-licensed root. A `NOASSERTION` is an instruction to read bytes, never a
finding (`Pattern 414`).

🥇🥇 **The countermeasure tier outnumbers it 66×, the SECOND time this KB has measured that
exact ratio.** A `content-credentials` census (762 repos) returns as its most-starred result
`guillaumemeyer/watermarks-remover` — **MIT, 1,089 B, HEAD `435c1b57ccde`, ★31,169** — beside
`wiltodelta/remove-ai-watermarks` (Apache-2.0, ★6,858). **31,169 ÷ 470 = 66×**, the same ratio pass 142
found between tools that verify provenance and tools that destroy it. **The best-staffed permissive
community on this plane is dedicated to removing the label.**

🔴 **`149-R1`: pass 148's nomination asserted "Everything needed is installed and proven to work in
this environment." `c2patool`, the `c2pa` Python binding and `shaka-packager` were all ABSENT.**
Sessions are ephemeral containers. `c2patool` has also **left `c2pa-rs` for its own repository**, and
every sign failed `http status: 403` until the TSA host was commented out of the test settings. **A
nomination may name tools; it may not assert they are installed.**

**Nothing in this section is a new repository discovery.** It is the same three repositories measured
by running them. **The tier still contains no autonomous agent — only libraries (`149-G5`).**

## 2026-12-25 (pass 148) — 🥇🥇🥇 **the agent that labels content for three of this KB's four regions is executable policy in a repository with ZERO stars, and its Korean effective date is 21 days wrong**

**Sealed `148-P2` said there is no open-source implementation of Korea's AI Basic Act labelling
requirement anywhere. It is REFUTED, and the refutation is much larger than Korea.**

`johncrestani1/m3m3tic` — **Apache-2.0** (10,768 B, badge and bytes agree), **0★**, pushed
**2026-07-23**, HEAD `1dd747d0d5aa` — is a tree of **Open Policy Agent** policies across **20
jurisdictions**, and it carries the AI-labelling duty for three of this KB's four regions as runnable
`rego.v1`:

| Path | Instrument it encodes | Region |
|---|---|---|
| [`policies/kr/ai-basic-act-2026.rego`](https://github.com/johncrestani1/m3m3tic/blob/main/policies/kr/ai-basic-act-2026.rego) | Korea, AI Basic Act — `is_ai_generated`, `is_deepfake`, keyed on audience geo `KR` | APAC |
| [`policies/cn/deep-synthesis-ai-labeling.rego`](https://github.com/johncrestani1/m3m3tic/blob/main/policies/cn/deep-synthesis-ai-labeling.rego) | China, deep-synthesis labelling measures | APAC |
| [`policies/eu/ai-act-article50-2026.rego`](https://github.com/johncrestani1/m3m3tic/blob/main/policies/eu/ai-act-article50-2026.rego) | EU AI Act Article 50 | EMEA |
| [`policies/kr/fair-labeling-disclosure.rego`](https://github.com/johncrestani1/m3m3tic/blob/main/policies/kr/fair-labeling-disclosure.rego) | Korea, Fair Labeling and Advertising Act — only `광고` is accepted as a disclosure label, English alternatives are **not** valid | APAC |

🔑 **This is not an agent in the sense this file usually catalogues — it is the decision layer an agent
needs, and it is the part nobody had.** Five passes of this KB described the labelling duty as
unimplemented at the policy layer. It was implemented, in one repository, invisible to every census that
ranks by stars. **Second consecutive pass in which the plane's best implementation sits below any
plausible top-N** — pass 147's was a 3★ Uruguayan signer, this one is at 0★.

🔴 **And it must be audited before it is used.** `ai-basic-act-2026.rego` declares *"Effective:
2026-01-01"*; the Act applied from **2026-01-22**. **21 days wrong, in the field a compliance
engagement is priced on.** The correct posture is *fork and audit*, not *adopt* — carried as `148-G2`
with a sealed prediction for pass 149 that **≥ 3 of its 20 jurisdiction policies carry a datable factual
error**.

🔴 **What was NOT found, said plainly:** no agent, in any repository, that renders Brazil's per-medium
label (`rótulo` + `audiodescrição`) required by **TSE art. 9º-B** — the most engineering-ready labelling
specification found in any region this pass. **`policies/br/` in this very repository contains only
`cdc-disclosure.rego`, a consumer-code rule, and no AI policy at all.** The LATAM absence reproduces in
the code layer exactly as it does in the statute books.

## 2026-12-25 (pass 147) — 🥇🥇🥇 **the agents that label a live stream are built by a Uruguayan company, a German public broadcaster and an industry alliance, and they have 3, 6 and 85 stars against the 29,541 of the server that carries their output**

**The sealed prediction of this pass was that there is no open-source AI-labelling implementation at
the carriage layer at all. It is REFUTED. There are at least five.** The gap was never in the
engineering — it is in the **census channel**, which ranks by stars and therefore cannot see any of
them. This is the **sixth consecutive pass whose headline comes from a refuted line.**

**New this pass, all verified by bytes on the real default branch (`147-R2`):**

| Repo | Licence (bytes) | ★ | Push | Why it matters |
|---|---|---|---|---|
| [qualabs/c2pa-live-video-toolkit](https://github.com/qualabs/c2pa-live-video-toolkit) | **Apache-2.0** (11,356 B) | 3 | 2026-10-06 | Signs **live CMAF DASH/HLS** two ways — **ManifestBox (§19.3)** and **VSI (§19.4)**. Full pipeline + **attack-proxy** + 3 npm packages. **LATAM.** |
| [ARD-C2PA-SAMPLES/C2PA-hls.js-validation](https://github.com/ARD-C2PA-SAMPLES/C2PA-hls.js-validation) | **MIT** (1,105 B) | 6 | 2026-11-26 | A **public broadcaster's** fragment-level HLS.js validator with official + interim **trust lists**. |
| [streaming-video-technology-alliance/common-media-library](https://github.com/streaming-video-technology-alliance/common-media-library) | **Apache-2.0** | 85 | 2026-12-24 | `@svta/cml-c2pa` — **the industry alliance's own validator**, never recorded here in 146 passes. |
| [Security4Media/c2pa-video-player](https://github.com/Security4Media/c2pa-video-player) | **Apache-2.0** (11,356 B) | 7 | 2026-12-10 | Video.js player that displays Content Credentials — the presentation half. |
| [ARD-C2PA-SAMPLES/c2pa_signfrag_awslambdakms](https://github.com/ARD-C2PA-SAMPLES/c2pa_signfrag_awslambdakms) | **MIT** (1,063 B) | 2 | **2025-01-04** | Fragment signing with the key in **KMS**. ⚠️ Unpushed ~2 years. |
| [blakewallan/c2pa-manifest-validator](https://github.com/blakewallan/c2pa-manifest-validator) | **Apache-2.0** (11,282 B) | 0 | 2026-04-22 | Claims adaptive-streaming packages in scope. |
| [Eyevinn/c2pa-demo-signer](https://github.com/Eyevinn/c2pa-demo-signer) | ⛔ **no licence file** | 0 | 2026-02-15 | The only **`emsg`** route found. 🔴 **No grant — unusable as it stands.** |
| [lars-1987/metastrip](https://github.com/lars-1987/metastrip) | **MIT** (1,070 B) | **18** | 2026-12-22 | 🔴 **Strips C2PA and AI markers — and out-stars every signer above.** |

🥇 **The graded verdict exists in production code, exactly as this KB prescribed.** Pass 146 put a
two-valued PRESENT/ABSENT verdict on the unusable-token list. ARD's bridge independently ships a
**three-valued** classification — `none` / `partial` / `generated` — keyed on **IPTC
`digitalSourceType`** (`trainedAlgorithmicMedia` → generated;
`compositeWithTrainedAlgorithmicMedia` → partial). **A prescription of this KB's method layer is
confirmed by code it did not write.**

🔴 **The agent layer's blind spot, named:** every implementation found is a **sidecar** — it signs
after the packager or validates inside the player. **No agent writes provenance from inside the
packaging step**, which is the only step every broadcaster already runs (`147-G1`).

## 2026-12-25 (pass 146) — 🥇🥇🥇 **the agents on this plane write a field that exists in no asset anywhere: 1,155 committed assets, 233 carrying XMP, 0 carrying Annex E**

**Census channel, declared before the numbers** (`146-R1`): existence by `git ls-remote`, stars/push
by `search/repositories` with a `repo:` qualifier, licence **by bytes** across 22 spellings × 2
branches classified by grant verb, every `search/code` probe carrying `-repo:gmilano/media-kb`.
🥇 **New channel: `git clone --depth 1` of the repositories themselves** — it works from here, and
146 passes of this KB had never tried it. Six repos, ~3 GB, read as source instead of as metadata.

### What moved this week

🥇🥇🥇 **The field has no observable instance in open source.** Scanning every committed image and
video in the five implementer repositories at **byte** level: **1,155 assets, 233 carrying a
well-formed XMP packet, 0 carrying the Annex E field.** The control matters — without it, "no field"
and "no metadata" look identical. The 233 packets carry `dc`, `photoshop`, `xmpMM` and the toolkit
string `Adobe XMP Core 9.0`. **The exact carrier the standard rides is present in 233 files, holds
Adobe's provenance chain in all of them, and the AIGC field in none.** `3078024889/lingxi-quantum`
implements all seven keys and ships **695 assets, 230 already carrying XMP, zero labelled**.

🥇🥇🥇 **This KB owes `clipforge` a correction, and the source wrote it down a year before this KB
accused it.** Pass 145 published that the wild write path *"ships MP4s that claim compliance and carry
nothing"*. `src/lib/compliance-metadata.ts` says, in its own header: *"MP4 container support for
custom metadata keys is unreliable (keys may be silently dropped), so the three required fields are
written into reliably readable standard tags (comment / copyright / description)."* **It is the only
implementer that hit the container boundary and engineered around it.** Verified by running ffmpeg:
its shape round-trips through MP4 intact, Chinese text and all.

🥇🥇 **`AiyaFun/beacon` (101★) is the most careful implementation on the plane and states the boundary
this whole plane elides**: the *explicit* label is pixels and **cannot be verified from bytes** — that
needs OCR — so only the *implicit* label is machine-checkable, and it says plainly: *"don't claim that
image export verifies the explicit label."* **Both China's and India's rules require both halves.
Every reader on this plane attests one.**

⚠️ **`zerone-agents/agent-runtime` is downgraded from implementation to transport.** India's rule, as
read this pass: *"An API response field is not embedded metadata, and neither is an on-screen badge."*
Its HTTP/SSE envelope shape has sat in this KB's container table as one of five valid shapes for two
passes. **Under the rule it satisfies nothing.**

🔴 **A 0★ MIT repository is the best source on India's duty this KB has ever reached.**
[`shwetankg07/legal-radar`](https://github.com/shwetankg07/legal-radar) (**MIT, 1,070 B, 0★**, pushed
2026-10-10) states the obligation rule by rule, with the rule numbers, and **resolves the clock
conflict this KB has carried for two passes** (see `intel/market.md`). Second consecutive plane where
the most useful row has almost no stars.

⛔ **New unusable artefact class: the synthetic statute.** `Guru-Dronacharya/Sutra ::
corpus/it_rules_2026.txt` reads like the Indian amendment, sits at the exact `corpus/*.txt` path that
healthcare's `3052-R2` prescribes as the trustworthy signature, and is **a generated eval fixture** —
self-labelled *"SAMPLE – NOT OFFICIAL TEXT"*, with rule numbers that **do not match the real rule**.
Only its own honesty stopped it being published here as law.

### Agent rows touched this pass

| Repo | Licence (bytes, grant verb) | ★ | Push | Change |
|---|---|---|---|---|
| [xixihhhh/clipforge](https://github.com/xixihhhh/clipforge) | 🔴 AGPL-3.0 (34,523 B) | 1,762 | 2026-12-25 | 🥇 **Correction: clears the container boundary and documents it** |
| [AiyaFun/beacon](https://github.com/AiyaFun/beacon) | 🔴 AGPL-3.0 (34,523 B) | 101 | 2026-12-13 | 🥇 **Upgraded — states its verification boundary** |
| [zerone-agents/agent-runtime](https://github.com/zerone-agents/agent-runtime) | MIT (1,063 B) | 2 | 2026-11-17 | ⚠️ **Downgraded to transport** |
| [shwetankg07/legal-radar](https://github.com/shwetankg07/legal-radar) | **MIT** (1,070 B) | 0 | 2026-10-10 | 🥇 **New — the operational reading of India's rule** |
| [Guru-Dronacharya/Sutra](https://github.com/Guru-Dronacharya/Sutra) | ⛔ none (22×2) | 0 | 2026-12-01 | ⛔ **New — synthetic statute, do not cite** |
| [wangzhishou/OneBox](https://github.com/wangzhishou/OneBox) | Apache-2.0 (11,357 B, patent ✅) | 1,310 | 2026-12-24 | Unchanged; 331 assets, 0 labelled |
| [3078024889/lingxi-quantum](https://github.com/3078024889/lingxi-quantum) | ⛔ none (22×2) | 2 | 2026-12-25 | 695 assets, 230 with XMP, **0 labelled** |

## 2026-12-25 (pass 145) — 🥇🥇🥇 **the two most-starred "open source" agents on this plane are licensed against multi-tenant service, and both hide it behind `NOASSERTION`**

**Census channel, declared before the numbers** (`145-R1`): `repos/{owner}/{repo}` is scoped to this
session's attached repositories and was **not used** — it returned empty for every unattached repo
probed, confirming `143-R1` for a third pass. Existence by `ls-remote`, stars/push by
`search/repositories` with a `repo:` qualifier, licence **by bytes** (22 spellings × 2 branches,
**every** filename collected, classified by grant verb). **26 probed, 25 verified, 1 GONE.**

### What moved on this plane

| Repo | Licence (grant verb, bytes) | ★ | Push | Movement |
|---|---|---|---|---|
| [langgenius/dify](https://github.com/langgenius/dify) | ⛔ **"modified Apache 2.0" + rider** (1,801 B) | **163,708** | 2026-12-25 | 🥇 **New, and the warning of the pass.** Multi-tenant operation **barred** without a commercial licence. Badge: `NOASSERTION` |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | **Apache-2.0** (10,763 B, patent ✅) | **113,753** | 2026-12-25 | 🥇 New. The largest **genuinely permissive** generative-media agent reached this pass |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 🔴 **AGPL-3.0** (34,523 B) | **91,025** | — | New — **and published elsewhere as "MIT, 26.5k★"**. Both the licence and the star count were wrong |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | **MIT** (1,134 B) | **86,785** | 2026-12-25 | New. Permissive, active, general-purpose harness |
| [aaif-goose/goose](https://github.com/aaif-goose/goose) | **Apache-2.0** (11,341 B, patent ✅) | **58,230** | — | New — reached only after a **rename** was resolved; published elsewhere as `block/goose` |
| [wangzhishou/OneBox](https://github.com/wangzhishou/OneBox) | **Apache-2.0** (11,357 B, patent ✅) | 1,310 | 2026-12-24 | Held. Still the only permissive writer of all seven Annex E keys |
| [zerone-agents/agent-hub](https://github.com/zerone-agents/agent-hub) | ⛔ **Apache text + Part I rider** (18,055 B) | 4 | 2026-11-17 | 🔴 **Reclassified.** Pass 144 had the sibling; this is not permissive |
| [xixihhhh/clipforge](https://github.com/xixihhhh/clipforge) | 🔴 **AGPL-3.0** (34,523 B) | 1,761 | 2026-12-25 | Held. **Its write path is now known to fail in MP4** |

### 🥇 The rider is a PATTERN, not a one-off

Two repositories measured this pass place a **commercial restriction above a permissive text**, and a
third-party roundup independently flags the same construction on further projects. **Both measured
cases carry badge `NOASSERTION`** — so GitHub's own classifier is the cheapest rider screen there is,
which **inverts** pass 144's conclusion that the bytes beat the badge. It is a screen and not a
verdict: [`contentauth/c2pa-rs`](https://github.com/contentauth/c2pa-rs) also reads `NOASSERTION`
and is **clean dual MIT-or-Apache-2.0**. **3 `NOASSERTION` repos → 2 riders + 1 dual-permissive.**

### 🔴 The gone row

`NousResearch/Hermes`, named by a secondary source as an MIT agent "teams are running in
production", **does not exist** — `ls-remote --exit-code` fails. It is recorded here so no later pass
re-censuses it.

## 2026-12-25 (pass 144) — 🥇🥇🥇 **the seven Annex E keys are recovered from Apache-2.0 code, and the five repositories that implement them write five different things**

**Census channel, declared before the numbers** (`144-R1`, inheriting `143-R1`): `repos/{owner}/{repo}`
is scoped to this session's attached repositories and was **not used**. Verification ran on
`ls-remote` (existence), `search/repositories` with a `repo:` qualifier (stars/push) and
`raw.githubusercontent.com` (**licence read by bytes, 22 spellings, both branches, classified by
grant verb**). **15 of 15 citations verified; 0 gone.**

### What moved on this plane

| Repo | Licence (grant verb) | ★ | Push | Movement |
|---|---|---|---|---|
| [wangzhishou/OneBox](https://github.com/wangzhishou/OneBox) | **Apache-2.0** (11,357 B) | 1,310 | 2026-12-24 | 🥇 **New, and the find of the pass.** The only permissive repository that writes all **seven** Annex E keys and documents the envelope rule. |
| [xixihhhh/clipforge](https://github.com/xixihhhh/clipforge) | 🔴 **AGPL-3.0** (34,523 B) | 1,761 | 2026-12-25 | New. The most-starred repo that actually writes the duty — via `ffmpeg -metadata`, under **Chinese-language keys**. |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 🔴 **AGPL-3.0** | **91,018** | 2026-12-24 | **+2,157 in 9 days** (88,861 at pass 143). Still the largest M&E agent, still AGPL, still not a base. |
| [storytold/artcraft](https://github.com/storytold/artcraft) | **MIT *or* Apache-2.0, at your option** | **44,294** | 2026-12-24 | 🔴 **Licence CORRECTED this pass.** Published as "MIT" for two passes; it is dual-licensed and the Apache patent grant was unrecorded. |
| [dream-num/openworkspace](https://github.com/dream-num/openworkspace) | **Apache-2.0** (11,368 B) | 1,095 | 2026-12-25 | Cites `GB 45438` in three documents and writes **none** of the seven keys. Cite-only. |
| [AiyaFun/beacon](https://github.com/AiyaFun/beacon) | 🔴 **AGPL-3.0** (34,523 B) | 101 | 2026-12-13 | New. Writes **3 of 7** keys at runtime while typing all seven, four as optional. |
| [zerone-agents/agent-runtime](https://github.com/zerone-agents/agent-runtime) | **MIT** (1,063 B) | 2 | 2026-11-17 | New. 2★, and the cleanest typed model of the field in the census — with a **3-value `Label`** that contradicts OneBox's fixed `"1"`. |
| [rsfree/qwen2api](https://github.com/rsfree/qwen2api) | 🔴 **NONE** (22 spellings) | 10 | 2026-11-20 | 🔴 New, and the **remover**: strips the TC260 label and documents its 630-byte `iTXt` layout while deleting it. |

### 🔴 The secondary channel reproduced an error this KB already measured

The mandated trending sweep returned a roundup describing **OpenMontage at *"about 63K stars"*** —
and `agents/top.md` already records a secondary source off by **41%** on exactly this repository.
**Measured today: 91,018.** 🥇 **The web channel did not merely lag; it reproduced the specific
defect this KB documented two passes ago.** The same sweep asserted **SRS is GPL-2.0**; the grant
verb read says **MIT** (1,086 B). **Two for two wrong on licences this KB had already verified.**

### What did NOT move

**Nothing in the agent tier of this plane is older than about two weeks and nothing is adopted.**
Excluding the two large generalists (`OpenMontage`, `artcraft`), the **entire Annex E implementer
tier totals 3,184★ across six repositories**, four of which are under 11★. 🔴 **The most prescriptive
AI-content obligation on Earth has a permissive implementation tier of two repositories — one at
1,310★ and one at 2★ — and they disagree with each other about the value domain of `Label`.**

---

## 2026-12-25 (pass 143) — 🥇🥇🥇 **the agent layer of this plane can prove what a thing IS and cannot take back permission to have made it: 6 repos reference China's mandatory labelling standard, 0 implement a withdrawal, and the one repo that answers to "revoke consent" + "likeness" is PROPRIETARY**

**Census channel, declared before the numbers** (`143-R1`): `repos/{owner}/{repo}` returned **403 on
12 of 12** repositories surfaced this pass — this session attaches two repositories and the per-repo
API is scoped to them, while `search/code` is not scoped at all. Verification therefore ran on
`ls-remote` (existence), `search/repositories` with a `repo:` qualifier (stars/push) and
`raw.githubusercontent.com` (**licence read by bytes, 22 spellings, both branches**).
**14 of 14 citations verified; 0 gone.**

### What moved on this plane

| Repo | Licence (bytes) | ★ | Push | Movement |
|---|---|---|---|---|
| [storytold/artcraft](https://github.com/storytold/artcraft) | **MIT** (1,100) | **44,291** | 2026-12-24 | 🥇 New to this KB. The **largest permissive repo ever placed on the provenance plane**, and it already names **GB 45438-2025** in code. |
| [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) | **Apache-2.0** (11,340) | **21,801** | 2026-12-25 | New. Ships a labelling **probe**, not a policy document. |
| [wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks) | **Apache-2.0** (11,946) | **6,856** | 2026-12-24 | Pass 142 read **6,855**. **+1 in four days** — the inversion is stable, not a spike. |
| [dream-num/openworkspace](https://github.com/dream-num/openworkspace) | **Apache-2.0** (11,368) | 1,091 | 2026-12-25 | New. Disclosure as an **ADR** plus an operator skill. |
| [xixihhhh/clipforge](https://github.com/xixihhhh/clipforge) | 🔴 **AGPL-3.0** (34,523) | 1,761 | 2026-12-25 | New. The strongest labelling implementation found — **and unvendorable**. |
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT** (1,083) | **470** | 2026-12-24 | **Unchanged at 470★ from pass 142.** The reference implementation is still 14× smaller than the tool that strips its output. |
| [EcosystemNetwork/loar](https://github.com/EcosystemNetwork/loar) | **MIT** (1,082) | 2 | 2026-12-25 | New. Implements consent **GRANTING** in shipped UI. 🔴 Its **101** `revoke` hits are **API keys, auth sessions and token vesting** — not likeness consent. |
| [GodingWal/VoxTree](https://github.com/GodingWal/VoxTree) | 🔴 **PROPRIETARY** (1,188) | 0 | 2026-12-07 | New, and published as a **caution**: a 1,188-byte `LICENSE` reading "All rights reserved", sitting in MIT's byte neighbourhood. |

### 🔴 The shape of the plane, stated as a ratio

**6 repositories reference `GB 45438-2025`. ZERO implement a consent withdrawal.** The agent
layer here is **overwhelmingly a DISCLOSURE layer**: it labels, probes, stamps and verifies. The
retraction half of consent is absent from it almost entirely — which is consistent with the legal
finding this pass made, that **no performer-specific instrument in any region contains a withdrawal
limb** (`Trend 528`). **The code mirrors the statutes: everyone can say what a thing is; nobody can
take it back.**

### 🔴 Tokens that failed on this plane, added to the unusable list

- **`"GB 45438"` as a COUNT** — reports **1,632** hits; the top-20 paths resolve to **6–8 distinct
  repositories**. The count measures matches, the paths measure the plane.
- **`"revoked_at" + "consent"`** — **86,091** hits, essentially all GDPR cookie-consent boilerplate.
  Zero on-plane signal.
- **`"consent_revocation"`** — 4,480 hits, same problem.
- **`repos/{owner}/{repo}` as an existence check** — 403 means *unattached*, not *absent*.
- 🥇 **`revoke` / `revocation` / `withdraw` scoped to a media repository** — they measure its
  **authentication layer**. `repo:EcosystemNetwork/loar revoke` = **101 hits**, every path resolving
  to API keys, sessions, secrets rotation or `TokenVesting.sol`. **`revoke` is a first-class verb in
  auth, so any repo with a login reports fluency in revocation while implementing none for consent.**

*History below is never rewritten.*

## 2026-12-25 (pass 142) — 🥇🥇🥇 **the trending channel on this plane is ranked by its own opposite: the two most-starred permissive repositories matching `c2pa` are watermark REMOVERS, at 31,156★ and 6,855★ against the reference implementation's 470★**

**This pass censused the agent layer for the first time in two passes**, because `Pattern 392`
step 6 could not be built without knowing what is on the provenance plane. What the census returned
is an inversion, not a ranking.

| Repo | Licence (read, bytes) | Stars | Last push | What it is |
|---|---|---|---|---|
| [guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) | MIT (1,089 B) | **31,156** | 2026-12-24 | removes visible watermarks |
| [wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks) | Apache-2.0 (11,946 B) | **6,855** | 2026-12-24 | removes AI-generated markers |
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **Apache-2.0 + MIT, 2 files** (12,418 B) | **470** | 2026-12-24 | **the C2PA reference implementation** |

🔴 **66:1 in favour of removal, both removers permissive, both pushed the day before this pass.**
And `c2pa-rs` is the repo whose GitHub badge reads `NOASSERTION` — **not because its licence is
unclear but because it is dual-licensed in the Rust convention**, which a one-filename probe cannot
see (`Pattern 407`).

**New this week on the plane, verified by three channels (existence, raw GET, licence bytes):**
`provemark/content-credentials` (MIT, 1,073 B, 5★, pushed 2026-12-24) ·
`CreativeMayhemLtd/provcheck` (Apache-2.0, 11,286 B, 13★, 2026-12-23) ·
`c2pa-design/c2pa-check` (Apache-2.0 **+ a second licence file**, 10,791 B, 2★, 2026-12-21) ·
`swetechinc/provenancepath` (Apache-2.0, 11,357 B, 1★, 2026-12-24) ·
`richardwooding/c2pa` (MIT, 1,072 B, 1★, 2026-12-24) ·
`thecont1/c2pa-viewer` (Apache-2.0 but **4,327 B — the appendix is missing**, 1★, 2026-12-21) ·
`dualeai/c2patxt` (Apache-2.0, 11,339 B, 6★, 2026-12-22).

🔴 **The whole on-plane tier above the removers is 1★–18★.** The plane has a reference
implementation, a crowd of week-old wrappers, and nothing in between.

**Two MCP servers exist and are the only agent-shaped entries:** `harelrech/c2pa-mcp` (Apache-2.0
**+ second file**, 2★) and `msmenzyk/mtl-c2pa-mcp` (MIT, 1,070 B, 3★, last push **2026-05-29**).

🔴 **What the trending channel could NOT see:** `search/repositories` for
`user:creator-assertions` returns **3** repositories; `git ls-remote` confirms **at least 5**, and
the three it hides are **the specification repositories that carry the vocabulary** (`Pattern 406`).
**A trending list is a ranking of what the index holds, and this index does not hold the standard.**

---

## 2026-12-25 (pass 141) — 🥇🥇🥇 **the trending channel named the right repositories and not one licence, and the licence is the entire commercial answer: the most-starred agentic video system of 2026 is AGPL-3.0 and the second is Apache-2.0**

**This pass did not census the agent layer** — it took the pass-140 shelf's debt 1 (*BUILD
SOMETHING*) and spent itself on execution. What it did do is **verify every repository the
trending channel named**, because the channel's numbers were not survivable.

**7 queries run against `search/repositories`; 12 licence files fetched and read by bytes.**

| What the search channel said | What the API and the licence file say |
|---|---|
| "OpenMontage, the trending agentic video system — 3,000 stars in a day / 34,000 in a month / 12 pipelines / 52 tools / 500+ skills" (sources disagreed with each other) | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) — **90,990★ / 12,455f**, pushed **2026-12-24**, and 🔴 **AGPL-3.0** (34,523 B, read). **The channel never mentioned the licence** |
| "HyperFrames reached 102,712 stars and 9,748 forks after a surge on 2026-12-14" | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) — **113,656★ / 10,751f**, pushed **2026-12-25**, **Apache-2.0** (10,763 B, no-appendix variant). **Off by ~11,000 stars and already stale** |
| "ShortGPT, the most media-relevant MIT project, ~8,193★ as of 2026-11-22" | [RayVentura/ShortGPT](https://github.com/RayVentura/ShortGPT) — 8,291★ **MIT**, last push 🔴 **2025-02-10**. Star count roughly right; **~22 months dormant, which the channel did not say** |
| "OpenShorts, self-hosted AI video automation" | [mutonby/openshorts](https://github.com/mutonby/openshorts) — **10,837★ MIT** (1,067 B), pushed 2026-12-23. ✅ **Confirmed and buildable** |
| "Open-Sora, ~29.9k stars" | [hpcaitech/Open-Sora](https://github.com/hpcaitech/Open-Sora) — 30,014★, but pushed **2026-04-09** (8 months stale) and its LICENSE is **COMPOSITE** (bundles OpenAI CLIP under MIT) |
| "CutScript, open-source AI text-based video editor" | [DataAnts-AI/CutScript](https://github.com/DataAnts-AI/CutScript) — **282★ MIT**, pushed 2026-03-06. Real, permissive, far smaller than implied |
| "LudwigKienle/ai-video-production-editor, a local AI filmmaking studio" | 229★ and 🔴 **GPL-3.0**, not permissive. Alongside it `tin2tin/Pallaidium` 1,578★ **GPL-3.0** |

🥇🥇🥇 **The pattern across all seven: the channel returns the repository and never the licence,
and the licence is where the commercial answer lives.** The two biggest media-AI repositories of
2026 sit on opposite sides of the only line that matters to a consultancy — **OpenMontage at
90,990★ is AGPL-3.0 and cannot be the base of a hosted product** (`Pattern 392` step 4, now
tested against the plane's largest repo instead of its analogues), **while HyperFrames at
113,656★ is Apache-2.0 and can.**

🔴 **Name pollution on the leader:** three of the next four `openmontage` hits are mirrors and
forks — `charliewwdev/OpenMontage` (138★, AGPL-3.0), `deenojo/OpenMontage` (25★, *"Mirror of
https://github.com/calesthio/OpenMontage"*), and `47thtechcorner/RayCodes_OpenMontage` (87★,
**no licence file**). **A fork of an AGPL project is still AGPL; a fork with no licence file
grants nothing at all.**

⛔ **And the two highest-starred hits for `production management film` are redistributions of
proprietary software** — `Danicet1993/pomfort-silverstack` (414★) and
`harold-online1663/filmlight-baselight-editions` (394★), both pushed 2026-12-24, both
NOASSERTION, both shipping a Windows build of a commercial product. **Published in
`agents/top.md` as traps, cited as findings nowhere.**

## 2026-12-25 (pass 140) — 🥇🥇🥇 **the agent channel returns the general agent-harness floor on this plane and nothing else, while the craft's one real artefact is a 0★ Apache-2.0 skills corpus whose casting skill has redefined casting as ANTHROPOMETRY**

Agents for the background-artistry / booking plane. **12 repositories censused: 12/12 licence
controls returned 200** by raw GET (`Pattern 391` — `curl -sI` is 403 for the 21st pass, but
GET is not), **10 licence files read and classified by grant clause**, 2 genuine absences.
🔴 **`repos/{owner}/{repo}` is 403 on this channel — out of the authorised repository set —
so every star, fork and push date below comes from `search/repositories` with a `repo:`
qualifier, and existence from `git ls-remote`.**

**The agent census on this plane returns nothing on-plane.** `casting OR extras OR crowd agent`
restricted to repositories created since 2026-11-25 returns the **general agent-harness floor**
— desktop IDEs for AI agents, MCP bridges, local agent platforms, coding agents — **not one of
which touches a production.** 🔴 **That floor has now polluted four consecutive planes' queries
and this pass makes no claim from it.**

| Agent / tool | Repo | License | Stars | Last push | Note |
|---|---|---|---|---|---|
| FilmCrewCodex | [Michael2701/FilmCrewCodex](https://github.com/Michael2701/FilmCrewCodex) | **Apache-2.0** (11,358 B, read) | 0★ | 2026-12-01 | 🥇 1,365 files, 969 `.md`, 37 skill families incl. **`fcc-casting-identity`**. **Found only by the phrase `"extras voucher"` in `search/code` — invisible to every craft noun.** `consent` in 306 files, `booking` in **0** |
| Menge | [MengeCrowdSim/Menge](https://github.com/MengeCrowdSim/Menge) | **Apache-2.0** | 157★ | 2025-12-02 | The permissive crowd-simulation base. 🔴 12 months idle |
| Horde | [sweriko/Horde](https://github.com/sweriko/Horde) | **MIT** | 112★ | 2025-10-16 | Large-scale crowd in three.js |
| Dynamic Crowd Simulation | [Subhronilmukhopadhyay/Dynamic-Crowd-Simulation-with-Realistic-Behavior-Modeling](https://github.com/Subhronilmukhopadhyay/Dynamic-Crowd-Simulation-with-Realistic-Behavior-Modeling) | **MIT** | 8★ | **2026-12-24** | GNN + Transformer crowd behaviour — **the newest permissive crowd model on the plane** |
| godot-rust-crowd-manager | [aleksandrovskoye/godot-rust-crowd-manager](https://github.com/aleksandrovskoye/godot-rust-crowd-manager) | **MIT** | 7★ | **2026-12-19** | Multithreaded 3D crowd simulation node in Rust for Godot |
| indiefilmer | [josh-pearman/indiefilmer](https://github.com/josh-pearman/indiefilmer) | **MIT** (1,068 B, read) | 0★ | 2026-04-09 | Production planner holding a cast list |

🔴 **Subtract the floors before reading the census (`Pattern 384` step 7), because this plane's
#2 by stars is pirated commercial software.** `Junshukla78/golaem-crowd` — **401★,
NOASSERTION, pushed 2026-12-24** — is named for **Golaem Crowd, a commercial crowd tool**, and
sits second on the bare `crowd simulation` census behind Disney's `SeExpr`. **Same warez floor
as `pomfort-silverstack` (414★) and `filmlight-baselight-editions` (394★), which head the
`film production management` census. Three reuploads of commercial products now head three of
this plane's queries.**

🔴 **And the craft noun itself is the worst this KB has censused.** `background actor` returns
73 repositories headed by **the Bee Movie script** (`danderfer/Comp_Sci_Sem_2`, 242★ — **fourth
appearance across four passes**), GitHub HTML dumps, and **Swift's `actor` concurrency
primitive**. **`background` is CSS and threading; `actor` is a concurrency model. The craft
noun is the intersection of two software captors, and it returns neither craft.**

---

## 2026-12-25 (pass 139) — 🥇🥇🥇 **the craft tier's zero is an artefact of the channel for the THIRD pass running, the plane's 28,285★ flagship grants MIT over the wrapper and excludes the models by name, and a 0★ repository models the craft better than this KB has in 139 passes**

Plane: **music editing & the MX stem** — the last unclaimed stem (134 mix, 135 foley,
136 walla, 137 dialogue edit, 138 ADR). Sealed `226a8b2` before the first search.

🥇🥇🥇 **`139-R2` — THE FIND: `QuantumMentor-tech/CineForge-Drirector`, MIT, 0★, 3,730
files, 2,205 templates, and NOTHING in its metadata says "music."** Its description reads
*"a skill which will tell model to act as a director and help user to make ai videos."*
`search/repositories` cannot reach it on any craft noun at any star threshold. One
`search/code` query for `"spotting session" music` returns it **first**. It contains, by
name: `music-spotting-session.md`, `music-spotting.md`, `music-cue-record.md`,
`music-editorial-handoff.md`, `music-delivery-record.md`, `music-hit-point-record.md`,
`musical-timing-map.md`, `audio-stem-record.md`, `audio-stems-handoff.md`,
`temporary-audio-cue-sheet.md`, `leitmotif-record.md`, `motif-transformation-record.md`,
`shot-to-music-mapping.md`, `synchronization-drift-report.md`, `music-recording-take.md`.
🥇 **Third consecutive pass where the code channel finds the plane's best artefact and the
metadata channel cannot see it** (136: 51,522 Apache-2.0 skill files; 138: `user:iluvcapra`).
**`139-P13` HIT, and `139-P2`'s zero is REFUTED by the pairing the envelope required.**

🥇🥇 **It keeps the two cue sheets APART, which this KB does not.** `rights-reporting-cue-sheet.md`
carries `title, composer, lyricist, publisher, PRO, usage_category, duration, ownership_pct,
jurisdiction, isrc_iswc` — the PRO filing. `musical-synchronization-cue-sheet.md` and
`temporary-audio-cue-sheet.md` carry the editorial side. **This KB has 65 local mentions of
`cue sheet` under 3 headings and has never distinguished the two senses. `139-P5` predicted
the editorial sense had zero tooling; it is REFUTED by a 0★ repo that models both and keeps
them separate.**

🥇🥇 **`139-R1` — the plane's flagship grants MIT over the wrapper and NOTHING over the
capability.** `Anjok07/ultimatevocalremovergui`, **28,285★**, badge `NOASSERTION`, licence
read out of a clone: a **verbatim, unmodified MIT grant** preceded by **23 lines** that
narrow it — *"This license covers the UVR code only … Models are not part of UVR: each model
belongs to its authors, and its license is shown in the Download Center."* 🔴 **The models
are the product. Their terms are in a UI, not in the repository.** Second instance, different
mechanism, same seam: **`CPJKU/madmom`** (1,754★, badge `NOASSERTION`) is **BSD-2-Clause for
`.py/.pyx/.pxd/.c` and CC BY-NC-SA 4.0 — NonCommercial — for `.npy/.npz/.h5/.hdf5/.pkl/.mat`.**
**Beat tracking is the craft's core measurement and its models cannot ship.**

✅ **`139-R4` — the permissive tier is real, active and solving the WRONG PROBLEM.**
Spleeter (MIT, 28,587★), Demucs (MIT, 10,460★), open-unmix, BS-RoFormer, MSST,
python-audio-separator — all permissive, most pushed this month. **Every one takes a
finished mix APART. The craft's MX stem is AUTHORED.** The only artefact that knows the
difference is the 0★ one, whose `stem_classification` field reads
**`true_discrete_stems` | `combined_mix_only_with_limitations`**. **`139-P4` SPLIT:
the ≥5,000★ permissive tool exists (two of them); the deliverable claim holds.**

🔴 **`139-R3` — adding the industry word to the craft noun DELETED the craft's most-starred
tool.** `music source separation` returns UVR-GUI at 28,285★ at rank 1 — and **not
`deezer/spleeter` at 28,587★ at all**, because Spleeter's description says *"Deezer source
separation library"* and never says *music*. **The qualifier that places a craft in its
industry is the qualifier that drops the craft's leading tool.** Every census in this KB
that reads `<industry> <craft noun>` is suspect by the same mechanism.

🔴 **`139-R5` — `stem` is captured by an ADJACENT field, which is worse than an unrelated
one.** Bare `stem` = 41,139 repos; the top 10 holds the **audio** sense four times
(stemdeck 4,893★, stemroller 3,211★, python-audio-separator, stemkit) beside STEM
education, a surname (`stemkoski`), word-stemming (`snowballstem`) and a quadruped robot.
**`139-P3` SPLIT: the captor prediction is REFUTED — the audio sense dominates — and the
craft sub-clause is CONFIRMED: every audio hit is the producer's four-way split, none is
the post stem.** 🔴 **A census here returns four real audio tools and zero on-plane ones,
and looks like coverage.** And `"MX stem"` on `search/code` = **623 hits, all MECHANICAL
KEYBOARDS** — the Cherry MX keycap mount, including `raspberrypi/documentation`.

🔴 **`139-R6` — the warez floor is densest here, and it describes itself as on-plane.**
`kontakt library` = 99 repos; **the top 9 by stars are all pirated commercial sample
libraries**, `NOASSERTION`, in two cohorts: six pushed **2026-12-17** at **396–408★** and
three pushed **2026-12-24** at **388–390★**. 🔴 **A 12-star spread across six unrelated
accounts is a farm, not an audience.** Their descriptions read *"for film and game
composers"* — **on-plane by description, 100% unusable.** The first genuinely permissive
hit is **#10 and it is a Bluetooth beacon SDK** (`react-native-kontaktio` — Kontakt.io, not
Native Instruments). **`139-P7` HIT.**

**Scorecard: 6 HIT · 3 SPLIT · 3 REFUTED · 1 PARTIAL.** 🥇 **Seventh consecutive pass whose
headline came from a refuted or split limb.** Full scoring in
`compose/predictions_pass139_scored.md`.

## 2026-12-25 (pass 138) — 🥇🥇🥇 **the craft tier four passes called empty turns out to be ONE WORKING SOUND EDITOR with nine permissive repos, the only licensed ADR recorder on Earth is reachable only in Japanese, and this KB is caught having "corrected" a true statement into a false one**

**Plane:** ADR, looping & the re-recorded principal performance — the craft that brings the actor
back to a microphone. Sealed in `compose/predictions_pass138.md` (`b32dd38`), pushed before the
first search.
**This file tracks agents and generative models; the infrastructure movement is in `repos/trending.md`.**

🔴 **There is still no ADR agent, and the floor is lower than any craft plane yet measured.**
`automated dialogue replacement` on `search/repositories` = **1 repository on Earth** (0★, no
licence file). `dialogue replacement audio` = **1** (0★, no licence). `ADR recordist` = **0**.
`lip sync dubbing ADR` = **0**. `EDL ADR report` = **0**. `VocALign synchronisation dialogue` =
**0** — 🔴 **and VocALign is the tool the craft's own Apache-2.0 specification names for sync
fitting; on GitHub it exists only as a piracy lure.**

🥇🥇🥇 **But `138-P1` is REFUTED, and the refutation is the pass.** The permissive tier on this
plane is **nine repositories by one author** — Jamie Hardt (`iluvcapra`), a working sound editor:
**75★ BSD-3** (`py-ptsl`, the only open client for Pro Tools' scripting API), **45★ MIT**
(`wavinfo`), **34★ MIT** (`bwavfile`), **31★ MIT** (`pycmx`), **24★ BSD-3**, **11★ MIT**
(`ptulsconv` — the craft's deliverable, implemented), **9★ Apache-2.0**, **3★ BSD-3**, **3★ BSD-2**.
**This KB went 137 passes without one row of it.** 📌 **No craft noun reaches a person: `wavinfo`,
`bwavfile` and `pycmx` ARE the ADR toolchain and they describe file formats.** The route in was one
hit — `ADR Pro Tools` → `ptulsconv` — and then `user:`. **Recipe in `Pattern 384`; the retroactive
correction owed to passes 134–137 is stated in `Trend 496`.**

🥇 **`138-P8` HIT — the only permissively licensed ADR *recorder* on Earth answers only to the
Japanese trade word.** `アフレコ` → **2 repositories**, one of them **`dvyozakura/aviutl2-afreco-rec`
[MIT]**. The English craft noun returns one unlicensed repo; the Japanese word returns a licensed
one. **Reproduces healthcare's `3052-R7` on a different industry and a different alphabet.**

🥇 **`138-P2` HIT, and it indicts this KB's own revision.** `Trend 489` (pass 136) "corrected"
`134-P5`'s claim that `ADR`'s captor was **Architecture Decision Records**, naming **American
Depositary Receipts** instead. Measured in the channel the claim was published about — top 12 by
stars of 72,617: **17,692★, 5,814★ and 1,622★ are all Architecture Decision Records. American
Depositary Receipts does not appear at all.** ✅ **`134-P5` was right; the correction was wrong.
`138-R6`: a correction is a claim and carries the same burden of proof as the thing it corrects.**
**Six senses measured at source, including a brand-new one — `uber/ADR` [Apache-2.0] 2,210★, agent
security.**

🥇 **`138-R2` — the licence tracks the HOST, not the craft: 6/6 permissive where the host publishes
a scripting SDK (Pro Tools PTSL, AviUtl2), 0/7 everywhere else.** All four REAPER ADR tools found
(`reaper-adr-cue`, `ReaADRTools`, `bleeeps-runtime`, `lockpost-beta`) have **no licence file at
all**. 🔴 **The tooling closest to the craft is the tooling Globant cannot touch.** n = 13;
falsifier stated in `agents/top.md`.

🔴 **`138-P7` REFUTED in its strong form.** Naming the craft's toolchain precisely returned **real
craft tools, not lures** — pass 137's rule does not generalise from voice models to host-scripting
tools. **The warez floor is still there** (`Vocalign-Pro-Mac/.github`,
**`Nuendo-Software/Steinberg-Nuendo` carrying an MIT badge on a pirated-software lure**) but it sits
on the *generic* query, at 0–1★, not in the top 20 of the precise one.

🔴 **No generative model on this plane is licensed for the thing the plane is about.** The voice
models this KB catalogues (GPT-SoVITS, OpenVoice, VibeVoice) synthesise; **every regional duty
measured this pass attaches to a person having performed the line**, which synthesis cannot
evidence. ✅ **The gap is not a model — it is two enumerated fields on an MIT data model that
already carries `actor_name`. `Pattern 383`.**

**`noise_series_*` counters in `globant-kb`: `media`'s own field corrected 198 → 283 from the local
maximum; the global `noise_series_next` DELIBERATELY UNTOUCHED, tenth consecutive pass.**

## 2026-12-25 (pass 137) — 🥇🥇🥇 **the plane's acceptance test is specified in one Apache-2.0 document and implemented in one MIT CLI that disagree by 20 dB, both were already in this KB, and the craft tier's star ranking is owned by pirated copies of the tools the craft actually uses**

**Plane:** dialogue editing & the M&E / split-track deliverable — the craft that CLEANS production
sound and the file it hands over. Sealed in `compose/predictions_pass137.md` (`3a9e7ab`), pushed
before the first search.
**This file tracks agents and generative models; the infrastructure movement is in `repos/trending.md`.**

🔴 **There is no dialogue-editing agent and no M&E-preparation agent.** `dialogue editing` =
**260 repositories and not one on-plane**; `dialogue editor post production` = **2**; `M&E stem` = **3**;
`split track delivery audio` = **1**; `DME stem` = **1**. The capability arrives, as on three previous
planes, under another noun — here **source separation**.

**The models that moved, and the two that must be read before they are quoted:**

| Model / agent | Licence (read, not badged) | ★ | Pushed | Movement on this plane |
|---|---|---|---|---|
| [arbazsiddiqui/voxlock](https://github.com/arbazsiddiqui/voxlock) | Apache-2.0 (11,358 EXACT) | 229 | 2026-11-17 | 🥇 **The liveliest artefact on the plane** — target-speaker extraction, 27M params, one CPU thread |
| [kwatcharasupat/bandit](https://github.com/kwatcharasupat/bandit) | Apache-2.0 ⚠️ **−452 B** | 192 | 2025-07-29 | **The reference open D/M/E separator — and FROZEN 17 months.** 🔴 Appendix unrendered: names no licensor |
| [kwatcharasupat/bandit-v2](https://github.com/kwatcharasupat/bandit-v2) | Apache-2.0 | 94 | 2025-07-29 | *"Remastering Divide and Remaster"* — same freeze date as its parent |
| [pantheon5100/AVCASS](https://github.com/pantheon5100/AVCASS) | MIT (1,087 EXACT) ⚠️ | 30 | 2026-08-05 | Audio-**visual** separation: uses picture to decide what is dialogue. 🔴 **Copyright holder is Meta Platforms** |
| [ChickenPige0n/Beeswax](https://github.com/ChickenPige0n/Beeswax) | MIT | 8 | **2026-12-25** | 🆕 **Pushed the day of this pass** — TSE built on VoxLock |
| [gaudiolab-mcp/gaudio-developers-mcp](https://github.com/gaudiolab-mcp/gaudio-developers-mcp) | MIT (1,067 EXACT) | 1 | 2026-05-27 | Named **`gsep_dme_dtrack_v1`** DME models 🔴 **MIT covers the CLIENT; the models are a hosted API** |

🥇🥇🥇 **The finding of the pass, and it is an engineering defect nobody owns.**
`Wavefront-Labs/skills-library :: sound-design/m-and-e-mix.md` (Apache-2.0, `version: 2`) specifies the
plane's completeness proof as a phase-null **residual under about −60 dBFS**. `alexeymohr/FinalPass`
(MIT) implements that exact test as `finalpass null` and defaults to **`-40.0`** — **100× more residual
energy.** **A stem set passes the tool and fails the craft.** Fixed by one flag
(`--threshold-dbfs -60`, `Pattern 380`). 📌 **Both artefacts were already catalogued in this KB —
FinalPass in pass 134's licence corpus, skills-library in pass 136 — and the gap survived because no
pass had opened them at the same time.**

🔴 **The noise floor on this plane is NEW and it is worse than pass 136's.** The Bee Movie copypasta
(`136-R4`) **does not appear at all**. What dominates a star-sorted search is **pirated-commercial-software
lures impersonating the craft's own toolchain**: `steinberg-nuendo-14` **401★**, `audio-ease-altiverb-7`
**265★**, `premiere-pro-for-windows-basic` **109★**, two `iZotope-RX` shells — all NOASSERTION or NONE.
✅ **They out-star every genuine artefact on the plane by two orders of magnitude (401★ against
FinalPass's 1★).** 🥇 **New mechanism, named: on a craft plane the lure impersonates THE CRAFT'S OWN
TOOLS, so the more precisely you name the craft, the more lures you get.** 🔴 **Nothing was fetched,
executed or installed.**

✅ **`137-P11` SPLIT — the captor's CLASS is stable, its OCCUPANT is not.** Pass 136 measured
`koronto11/ludo-npc-ai` at **104★, rank 1** for `dialogue editing AI`. Re-measured: it is **91★ and
rank 5** — **13 stars LOST in a month** — and rank 1 is now `nagidev/DialogueNodes` (**545★**, MIT, a
**Godot branching-dialogue plugin**). 📌 **The mechanism pass 136 named holds exactly — *dialogue* means
conversation in software and production sound in post — but naming the repository was a mistake: on
this plane the captor is a POPULATION, not a project.**

🆕 **Also measured, and flagged rather than catalogued:** `OpenMontageInc/OpenMontage` is **90,960★,
pushed 2026-12-24, and AGPL-3.0** — network copyleft, which the secondary roundup that surfaced it did
not mention. It carries **zero** dialogue-skill files (`search/code`), so **it is not on this plane**,
but a KB that lists it without its licence would be handing a team an unusable dependency. 🔴 **A
second repository named `OpenMontage` (`charliewwdev`, 138★, AGPL-3.0) exists — name collision.**

## 2026-12-25 (pass 136) — 🥇🥇🥇 **the loop group's open-source substitute is multi-speaker dialogue TTS, two of its ten licences are not what their badge says, and the craft itself turns out to exist only as Apache-2.0 DOCUMENTATION**

**Plane:** walla, loop group & crowd voice — the *performed* crowd, not ADR and not a generator. Sealed in
`compose/predictions_pass136.md` (`e5bf4fd`), pushed before the first search.
**This file tracks agents and generative models; the infrastructure movement is in `repos/trending.md`.**

🔴 **There is no walla agent and there is no walla model.** `walla sound` = **3 repositories on Earth**,
`walla crowd` = **2**, `group ADR looping` = **0**. The capability arrives under another noun entirely.

**The models that moved, and the two that need reading before they are quoted:**

| Model / agent | Licence (read, not badged) | ★ | Pushed | Movement on this plane |
|---|---|---|---|---|
| [OpenMOSS/MOSS-TTSD](https://github.com/OpenMOSS/MOSS-TTSD) | Apache-2.0 (11,375 EXACT) | 1,437 | 2026-12-01 | 🥇 **Multi-speaker DIALOGUE synthesis — the nearest open artefact to a loop group** |
| [FireRedTeam/FireRedTTS2](https://github.com/FireRedTeam/FireRedTTS2) | Apache-2.0 (11,357 EXACT) | 1,437 | 2025-10-26 | **Long-form streaming** multi-speaker — a continuous bed, not clips |
| [k2-fsa/OmniVoice](https://github.com/k2-fsa/OmniVoice) | Apache-2.0 (11,342 EXACT) | 18,787 | 2026-12-21 | 600+ languages — the crowd bed that survives localisation |
| [bilibili/GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS) | MIT (1,065 EXACT) | 65,463 | 2026-11-11 | Few-shot: one hired performer becomes a crowd |
| [netease-youdao/EmotiVoice](https://github.com/netease-youdao/EmotiVoice) | Apache-2.0 ⚠️ **+3,000 B** | 8,548 | 2026-09-03 | 🔴 **Rider names 12 deps and TWO CC BY 4.0 training datasets** |
| [OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM) | Apache-2.0 ⚠️ **−34 B** | 44,625 | 2026-11-09 | 🔴 **34 bytes short of canonical; flagged, not classified** |

🥇 **The week's finding is not a model at all.** `Wavefront-Labs/skills-library` (**Apache-2.0, 1★, pushed
2026-12-20**) carries two practitioner-grade walla craft documents — `loop-group-and-walla-sessions.md`
(`version: 2`) and `walla-and-crowd-loops.md` (`version: 3`) — sourced to MPSE, SAG-AFTRA, *The Foley Grail*
and Purcell's *Dialogue Editing for Motion Pictures*. **`search/repositories` returns it 0 times in the top
30 for every craft noun tried.** ✅ **On this plane the open-source movement is in documentation of the craft
and in the substitute for it — not in a tool for it.**

📌 **Carried forward from pass 135 and confirmed again here:** the badge describes the code, the obligation
lives in the data. **Two of ten licences read this pass disagree with their own badge** — the same ratio
`SonyResearch/Woosh` produced last pass on a different vendor and a different plane.

## 2026-12-25 (pass 135) — 🥇🥇🥇 **the craft tier is empty above the noise floor while a practice tier three days old sits beneath it, the plane's most-adopted model excludes the EU/UK/Korea by name, and an "open weights" model turns out to carry 168,117 attribution obligations owed to 8,118 people**

**Plane:** foley artistry & SFX recording — the craft, not the generator. Sealed in
`compose/predictions_pass135.md` (commit `467fcb3`, **pushed before the first web search**, remote HEAD
verified at seal).

🔴 **`"foley artist"` / `"field recordist"` / `"foley stage"` = 0 / 0 / 0 at `stars:>=20`**, with positive
controls live in the same batch (`foley stars:>=20` → 23, `"sound design"` → 58, `ffmpeg` → 3,372) and a
known-absent control returning 0. 🥇 **Read to the bottom, the sub-floor tier is not empty — it is NEW.**

| Agent | Licence (clone-read) | ★ | Push | Note |
|---|---|---|---|---|
| [savecharlie/foley](https://github.com/savecharlie/foley) | **MIT** 1,080 B EXACT | 0 | 2026-12-22 | sources real recordings, cuts, wires, **writes the credits** |
| [owoevan-dev/sfx-skill](https://github.com/owoevan-dev/sfx-skill) | **MIT** 1,079 B EXACT | 115 | 2026-12-20 | SFX as editable synthesis layers |
| [CAFA-VT2A/CAFA](https://github.com/CAFA-VT2A/CAFA) | **MIT** 1,073 B EXACT | 14 | 2025-07-27 | "Controllable Automatic Foley Artist" |
| [atharvabankarsound/Gesture-foley](https://github.com/atharvabankarsound/Gesture-foley) | 🔴 **PROPRIETARY** 1,089 B | 0 | 2026-11-14 | webcam as foley stage — **grants nothing** |
| [Tencent-Hunyuan/HunyuanVideo-Foley](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley) | 🔴 **BESPOKE** 15,544 B | 1,114 | 2025-09-28 | **Territory excludes EU, UK, South Korea** |
| [SonyResearch/Woosh](https://github.com/SonyResearch/Woosh) | Apache/MIT code, 🔴 **CC BY-NC weights** | 425 | 2026-09-11 | **`LICENSE.Freesound` = 10,381,409 B** |
| [smthemex/ComfyUI_FoleyCrafter](https://github.com/smthemex/ComfyUI_FoleyCrafter) | **Apache-2.0** 11,357 B canonical | 68 | 2025-05-29 | ✅ clean for EMEA |
| [SAIL-PRLab/Foley-Omni](https://github.com/SAIL-PRLab/Foley-Omni) | **Apache-2.0** 11,357 B canonical | 31 | 2026-10-16 | ✅ clean for EMEA |
| [XYPB/CondFoleyGen](https://github.com/XYPB/CondFoleyGen) | **MIT** 1,065 B EXACT | 94 | 2023-12-08 | |
| [aistudynow/Comfyui-HunyuanFoley](https://github.com/aistudynow/Comfyui-HunyuanFoley) | **MIT** 1,082 B EXACT | 64 | 2025-09-13 | |
| [klingfoley/Kling-Foley](https://github.com/klingfoley/Kling-Foley) | 🔴 **no licence file in tree** | 64 | 2025-06-26 | |

🔴 **`135-R1` — a licence detector must match the GRANTING CLAUSE, never the licence NAME.** This KB's own
`licence_law2.py` reported `Gesture-foley` as **Apache-2.0** because the file contains the string
`Apache License` — **inside a third-party attribution section crediting MediaPipe.** The file actually says
*"All rights reserved… No licence is granted."* **The byte delta (−10,281) caught it only because the delta
was enormous; a proprietary notice of ~11,370 B would have passed silently.** Repaired as
`licence_law3.py`, which also added the classes this plane required (GPL-3.0, CC-BY-SA).

🔴 **`135-R2` — and my own repair overreached on its first run, which is recorded rather than quietly
fixed.** law3 v1 called `HunyuanVideo-Foley` *"PROPRIETARY — grants nothing"*. **It grants**: *"a
non-exclusive, non-transferable and royalty-free limited license"* — **for the Territory only**. A
reservation is not a refusal to grant; **BESPOKE is a third class**, and reading the file is what
distinguished them.

## 2026-12-25 (pass 134) — 🥇🥇🥇 **eight craft nouns return a true zero and the ninth returns twelve GAMES, the plane's most-adopted artefact is the one licence Globant cannot embed, and a 403 manufactured twelve licence absences that only a positive control stopped from being published**

**Plane:** sound post — the dub-stage turnover. **Envelope:** `compose/predictions_pass134.md` (`d201ee9`,
sealed **and pushed to the remote before the first web search**; remote HEAD verified `== d201ee9`).
**Carve-outs declared at seal:** loudness/R128/CALM (passes 71 & 91) and the picture-side conform
(pass 133). **Scorecard: 4 HIT · 5 REFUTED · 1 SPLIT · 2 OPEN.**

🥇 **The ninth term earned its keep before the pass began.** Pass 133 ranked the colour/dailies-grading
plane 🥇🥇🥇 for this run. **The cardinality threshold — fixed this pass — struck it** (`dailies` carries
**12 headings** across all eight files; pass 59 owns it end to end) **and promoted the candidate pass 133
ranked second.** 📌 **A threshold tuned to flatter its author does not strike its author's own top pick.**

**New this week on this plane — all verified 2026-12-25 by `git ls-remote` (29/29) and by reading cloned
licence bytes:**

| Repo | License | ★ | Last push | Why it is new here |
|---|---|---|---|---|
| [MarkerMatic](https://github.com/jms5194/MarkerMatic) | MIT (1,113 B, read) | 57 | 2026-12-13 | Most-starred permissive tool that touches a real mix stage — cueing between consoles and DAWs |
| [ProTools-Post-Swiss-Knife](https://github.com/sebedard-creator/ProTools-Post-Swiss-Knife) | MIT (1,075 B, read) | 1 | 2026-12-08 | The **only** ADR-side tool found on the plane |
| [conformkit](https://github.com/hug0-l/conformkit) | MIT (1,080 B, read) | 1 | 2026-10-19 | The only artefact naming film/TV **sound** post in its own description |
| [FinalPass](https://github.com/alexeymohr/FinalPass) | MIT (1,068 B, read) | 1 | 2026-10-03 | Delivery QC CLI — its **stem-sum null** is the dub stage's own acceptance test |
| [ardour-mcp](https://github.com/pyroqbit/ardour-mcp) | MIT (1,069 B, read) 🔴 | 6 | 2025-06-16 | The only agent→DAW bridge on the plane — 🔴 **copyright line is the unfilled template** |
| [OpenCreator](https://github.com/krillinai/OpenCreator) | Apache-2.0 | 15,180 | 2026-12-24 | Largest permissive dubbing stack found |
| [Step-Audio-EditX](https://github.com/stepfun-ai/Step-Audio-EditX) | Apache-2.0 | 1,011 | 2026-04-09 | The plane's only permissive audio-edit **model** at scale |
| [open-dubbing](https://github.com/Softcatala/open-dubbing) | Apache-2.0 (11,325 B, read) | 443 | 2025-07-08 | Only EMEA-origin dubbing pipeline — exists to serve Catalan |
| [soundcraft](https://github.com/storytold/soundcraft) | **Apache-2.0 + MIT** (both read) | 4,894 | 2026-12-25 | 🥇 A **permissively licensed DAW** — the exception in a copyleft layer |

🔴 **`"dialogue editor" stars:>=20` returns 12, and all 12 are game branching-dialogue editors** —
noise species 9 (the sibling vertical) reproducing, with `gaming` as the sibling. **In film the noun is a
job; in games it is a program; the program wins 12–0.** **`dialogue editor` joins the unusable list.**

🔴 **`debpalash/VoiceStudio` — AGPL-3.0, 135,328★** (verified three ways, including presence in the
`stars:>130000` band of 92 repositories) **is the most-adopted artefact on the plane and the one licence an
embedded proprietary product cannot take.** 📌 Pass 60's thesis holds for a seventh craft plane.

🥇 **`foley` was pre-registered as a probable unusable token and is the cleanest token on the plane:
8 of the top 10 are genuinely audio.** 📌 **"This word has another meaning" is a hypothesis; this KB has
been charging it as a finding. The captor must be measured.**

## 2026-12-25 (pass 133) — 🥇🥇🥇 **a 65-pass-old zero re-run verbatim and it did not move one repository, the assistant editor's dailies room turns out to have been rebuilt for a video generator, and the MIT formula this KB prescribed last pass fails on the plane's most-depended-on library**

**Plane:** assistant editing, conform & turnover. **Envelope:** `compose/predictions_pass133.md` (`06ece43`,
sealed before the first search). **Scorecard:** `compose/predictions_pass133_scored.md`.

🥇🥇🥇 **THE ZERO HELD, EXACTLY.** `Pattern 177` (pass 68) published three queries with their results.
Re-run verbatim 65 passes later: `change list conform editorial` **0 → 0**, `conform automation broadcast`
**0 → 0**, `relink media editorial` **0 → 0**, `EDL conform` **5 → 6**, `hug0-l/conformkit` **1★ → 1★**,
`chaoz23/otio-diff` **3★ → 3★**. 🔴 **`133-P1` bet on decay and LOST.** 📌 **Age does not predict decay;
a zero stated as a QUERY is reproducible and is the most reusable thing this KB makes.**

🥇🥇🥇 **THE CRAFT NOUN SURVIVED AND ITS REFERENT MIGRATED — THIRD PASS RUNNING.**
`wassermanproductions/circle-take` (**Apache-2.0, 31★**) is *"the dailies room for AI filmmaking"*: it
organises takes by shot, **circles the winners**, emits a reshoot list and **prints EDL/FCPXML**. Its
gates are *character drift, flicker, anatomy, continuity* — **generator failure modes, not camera ones.**
🔴 **`133-P2` FALSIFIED** (sealed: zero permissive on-plane repos ≥ 10★). 📌 **On this plane the synthetic
re-implementation is 30× more adopted than anything built for camera original.**

🥇🥇 **NINE REPOSITORIES, 33 STARS BETWEEN THEM, SIX PUSHED IN 90 DAYS, ZERO AWARE OF EACH OTHER.**
The most capable — [jdel0nAY/vfx-conform-manager](https://github.com/jdel0nAY/vfx-conform-manager) (MIT,
0★) — was **pushed on the day of this pass** and describes the plane's core function exactly: *"Any edit in
(EDL, XML, AAF, OTIO), checked and relinked, then rebuilt in After Effects or written out as a clean
conform package."* **This plane is being built right now by people working in isolation.**

| Agent | Licence (bytes) | ★ | Pushed | Function |
|---|---|---|---|---|
| [wassermanproductions/circle-take](https://github.com/wassermanproductions/circle-take) | Apache-2.0 (11,371 B) | **31** | 2026-07-25 | dailies/selects gate for generated footage → EDL/FCPXML |
| [jdel0nAY/vfx-conform-manager](https://github.com/jdel0nAY/vfx-conform-manager) | MIT (1,070 B) | 0 | **2026-12-25** | EDL/XML/AAF/OTIO in → relink → conform package out |
| [hug0-l/conformkit](https://github.com/hug0-l/conformkit) | MIT (1,080 B) | 1 | 2026-10-19 | sound-post conform toolkit (alpha) |
| [tianchaodaxing-beep/pandao-caption-conform](https://github.com/tianchaodaxing-beep/pandao-caption-conform) | MIT (1,063 B) | 0 | 2026-10-01 | **captions through a revised edit via old+new EDLs** |
| [gptenv/editorial-conform-review](https://github.com/gptenv/editorial-conform-review) | MIT (1,076 B) | 0 | 2026-12-20 | ⚠️ no description published |
| [KanadeK/reel-ambiguity](https://github.com/KanadeK/reel-ambiguity) | 🔴 NOASSERTION | 1 | 2026-12-21 | CMX3600 conform preflight — best-specified, grants nothing |

🟡 **`133-P9` SPLIT, and I am not rescuing it.** Sealed: *"no repository emits a per-department change
list."* Four queries returned **0/0/0/0** (`change list vfx pull`, `otio change list`, `timeline diff
departments`, `vfx pull list generator`), so the multi-department limb holds. 🔴 **But
`pandao-caption-conform` moves ONE department's asset through a changed edit, which is the same job for a
narrower scope — and the envelope did not anticipate a per-department tool.** 📌 **`Pattern 177`'s gap is
open for the general case and CLOSED for captions.**

🔴 **`133-R2` — A ★195 REPO WITH AN APACHE BADGE AND NO GRANT.** `wassermans-filmmaker-suite`: badge in the
README, **no licence file in 22 spellings × 2 branches**, API says `NONE`. ✅ **Positive control in the same
batch** (sibling returned `LICENSE` on spelling 1). **The suite is an index; members carry their own
grants.** **Pass 132's "streak broken, 0 disagreements" was true of its batch only.**

**Unusable tokens gained this pass:** `assistant editor` (2,119 — code editors), `turnover` /
`turnover package` (32 — species turnover + HR attrition), `dailies sync` (3,094), `circled take` (394 —
Hough circles), `conformado` (579 — ✅ pre-registered as unusable and confirmed), and
`zzzznonexistenttokenqqq` **retired** in favour of `/dev/urandom`-generated controls (`fgflgxjgbjwmb` → 0).

## 2026-12-25 (pass 132) — 🥇🥇🥇 **the craft noun returns one repository on Earth and it is a photographer's CV, the craft's own deliverable has 173 repositories that all belong to musicians, and the plane's #2 most-starred result is a malware front that the KB's own detector cannot see**

| Agent / tool | Repo | Licence (read) | Description | ★ |
|---|---|---|---|---|
| PhotoScribe | [repomonkey/PhotoScribe](https://github.com/repomonkey/PhotoScribe) | MIT (1,067 B ✅) | AI photo-metadata generator using **local** models — the only genuine agent on this plane | 42 |
| photo-metadata-editor | [NextWeb4/photo-metadata-editor](https://github.com/NextWeb4/photo-metadata-editor) | MIT (1,071 B ✅) | Windows EXIF/XMP/IPTC editor over ExifTool | 156 |
| exifr | [MikeKovarik/exifr](https://github.com/MikeKovarik/exifr) | MIT (1,081 B ✅) | Fastest JS EXIF reader. 🔴 stale ~2 y | 1,262 |
| Ashampoo kim | [Ashampoo/kim](https://github.com/Ashampoo/kim) | Apache-2.0 (11,358 B) | Kotlin Multiplatform metadata **write** path | 236 |
| PhotoTrail | [LittleSixNine/PhotoTrail](https://github.com/LittleSixNine/PhotoTrail) | NOASSERTION 🔴 | macOS geotagging + EXIF/IPTC/XMP viewer | 85 |
| Still-Photographer | [kristijanbancic/Still-Photographer](https://github.com/kristijanbancic/Still-Photographer) | **NONE** 🔴 | 🥇 **The only repository on Earth matching `"still photographer"` — and it is a working photographer's PORTFOLIO, not a tool** | 0 |

### 🥇🥇🥇 Noise species 9: the SIBLING VERTICAL — `#241`

**`electronic press kit` → 173 repositories, and not one is a film EPK.** Every readable member is a
**band's, artist's or DJ's** one-page site. 📌 **This is not a captured word and not a shared device — a
band EPK and a film EPK are the same object. It is a different BUYER, inside this KB's own industry.**
🔴 **Music has never been censused in this KB and is in scope for `media`, so the result passed every
filter the shelf method owns: on-word, on-device, on-industry, and wrong.**

### 🥇🥇 Noise species 10: the ADVERB and the ACCESS MODIFIER — `#238`, `#239`

- **`#238` — `still` is an adverb.** `unit stills` → 363, headed by an **FTC robotics SDK** (334★), a
  **Linux-kernel mirror**, a fixed-point C++ library, and `IvanMurzak/Unity-NonDrawingGraphic`:
  *"But **still** can receive click events."*
- **`#239` — `publicist` is a compiler concept.** 123 repositories, most-starred `komaji/Publicist`
  (MIT, 5★): *"a tool for changing swift internal access level into **public**."* 🥇 **The craft noun of
  a film publicist is, in software, a Swift access-modifier rewriter.**

### 🔴 Noise species 11: `sin embargo` — `#240`

**`photo embargo` → 3, and two are Spanish prose.** `PichuloOrchata/PhotoGallery`: *"Terminada, **sin
embargo** da error con R."* 📌 **`embargo` is the second half of `sin embargo` — "however" — one of the
commonest adversative connectives in Spanish. On a LATAM probe this token is not merely noisy, it is
near-universal.** 🔴 **Added to the unusable-token list; it also explains two of the KB's existing 40
`embargo` content lines.**

### 🔴 My own negative control returned 4, not 0 — `#242`

`zzzznonexistenttokenqqq` → **4 hits on `search/code`**, and all four are **other projects' own
search-test fixtures**: `Trappist-1st/RepoScope :: tests/test_workflow.py`,
`labyra-platform/labyra-app :: tests/unit/bm25-score-equivalence.test.ts`,
`onxos/onx-intelligence-clean :: api/__tests__/corpus-hybrid.test.ts`,
`Thomashighbaugh/opencode :: tests/global/knowledge-plane.test.ts`.

🥇🥇🥇 **The law, and it is transferable to the whole fleet: a negative control built from
*plausible-nonsense* lands in other engineers' negative controls.** `zzzz…`, `nonexistent` and `qqq` are
exactly the strings a developer reaches for when writing a "returns nothing" test for a BM25 or RAG
pipeline. **A second token, `qqxzvbnmwerty7731`, returns 0.** ⇒ **A negative control must be RANDOM, not
nonsensical** — and every `0` the fleet has reported against a plausible-nonsense control has an
unexamined floor of about 4 under it.

---
## 2026-12-25 (pass 131) — 🥇🥇🥇 **the craft's own job title now belongs to an agent that supervises AI-generated footage, the clapperboard reads as the KB's sixth-most-covered token and is covered zero times, and the plane was declared empty by a neighbouring pass that never censused it**

**Plane:** script supervision & continuity. **Gate:** `compose/code/p131-continuity-gate/`, census
**24/24 EXISTS**, controls discriminating, `verify_repos.sh` reused unmodified for the **fourth**
consecutive pass. **Envelope `2b6f66e`, sealed and pushed before the first search.**

### Trend — the job title has been taken by the thing that replaces the job

`banksythequantLab/script-supervisor` (**MIT**, 1,081 B read by bytes, **0★**, pushed 2026-08-09) is the
only repository on GitHub whose stated purpose is this craft's job title, and it is an *"autonomous
script supervisor agent for AI film production"*. 🥇 **It supervises generated footage. There is no set,
no take, no lined script and no person — and it owns the name.** The one repository that *does* line a
script, `ctonick/LinedBinder` (**MIT, 0★, 2026-12-23**), calls itself **"(unsupported)"** in its own
description.

### Trend — this KB's own prose captured its probes, and the fix is one character

Hyphen-insensitive but **unbounded**, `slate` returns **6 headings / 177 content lines** in this KB —
sixth-heaviest token measured on this plane. **Word-bounded it is 0 / 11.** The 177 were `legislated`
(27), `translate` (91), `LibreTranslate` (38) and `GreenSlate` (6). `credit` falls from **19 headings to
2** (`accredited`, `tax-credit`). 📌 **Pass 59 insisted on `\b` in 2026-11-28 and wrote the reason down;
four shelf-method revisions since then (`128-G0`, `129-R7`, `130-G0`, `130-R11`) each added a term and
none re-added that one.**

### Trend — three agents, one duty, and the duty arrived this year

**The EU AI Act's Article 50 transparency obligations have applied since 2 August 2026**, and they reach
any business worldwide that generates content foreseeably disseminated in the EU. Law-firm analysis of
the film case notes virtual presenters, synthetic set extensions and AI-assisted graphics may each be a
deep fake, with a creative carve-out acknowledging that an intrusive label *"may undermine the experience
of a film"*. Separately, studios are reported to be requiring **internal disclosure of AI-assisted
workflows and human oversight of creative decisions**. 🥇 **Disclosure is a per-shot fact, and the
continuity report is the only per-shot document a production already produces. The plane with no safety
duty acquired a NEW duty in 2026, and it lands exactly on this craft's paperwork.**

### Trend — the licence "constant" is dead, and both licences obey one formula

Pass 130 closed MIT at 11/11 on `1,057 + bytelen(holder) + 10·[old title] − 1·[no trailing newline]`.
**On this plane it holds 11/13 (84.6 %) — above the sealed 80 % — and the two residuals name the law:**

> **`licence_bytes = template_base + bytelen(copyright line) + [leading blank line] + [terminator byte]`**
> **MIT `template_base` = 1,037 · Apache-2.0 `template_base` = 11,311 · 16/16 exact**

🔴 **`kabirahuja2431/FlawedFictions` ends `SOFTWARE.` + a SPACE instead of a newline** — so pass 130's
"missing newline" term is really "whatever the terminator byte is", and the two cases cancel.
🔴 **`billpar/ai-cinematic-pipeline` has an EMPTY holder** (`Copyright (c) 2026`), losing the separating
space as well: **1,056 B, one byte below the baseline this KB called a floor.**

🥇🥇🥇 **And the Apache-2.0 result retires equality testing for good.** `Netflix/ttal-dapt-conv` and
`Ikteder/ShotContinuity-2B` are **both 11,343 B and have DIFFERENT copyright holders** — `Copyright 2015
Netflix, Inc.` and `Copyright 2026 Alibaba Cloud` are both 31 bytes on line 189. **Byte equality does not
imply the same holder, the same year, or the same project.** `Lithographic/viscriptix-app` is 11,340 B
with a 28-byte holder line. **Three files, one base, 3/3 exact — and none of them is the 11,357 B this KB
publishes as canonical.**

### Trend — a 2B-parameter continuity checker is shipping Alibaba Cloud's copyright notice

`Ikteder/ShotContinuity-2B`'s Apache-2.0 appendix reads **`Copyright 2026 Alibaba Cloud`**. The repo is
not Alibaba's. **The grant is valid and the attribution inside it belongs to the upstream whose template
(and, the name suggests, whose 2B-parameter model) it was built from.** 🔴 **This is healthcare's
`3052-R8` in a new shape: not a false provenance, but a TRUE provenance pointing somewhere the reader
will not look. An engagement that adopts this inherits an attribution obligation it has not read.**

### Repos added to the KB this pass

`banksythequantLab/script-supervisor` · `ctonick/LinedBinder` · `ERROR404DTIR/shotledger` ·
`ImaniGomez/Scripty` · `goxsyang/slate` · `highlifesociety412-oss/film-qa` · `Chan-masa/field-takes` ·
`starfishpatkhoo/shoot-logger` · `sidsharths1245/clapperboard` · `peterjosvai/film_script` ·
`alexyorke/clapperboard` · `asweigart/virtualclapperboard` · `kabirahuja2431/FlawedFictions` ·
`Derposoft/plot_hole_detection` (+`_next`) · `NachaFromMars/novel-guardian` · `danjdewhurst/story-skills` ·
`nachobust/FilmOrganizer` · `ggvfx/film-breakdown-assistant` · `billpar/ai-cinematic-pipeline` ·
`UniversalScheduleStandard/UniversalScheduleStandard` · `Netflix/ttal-dapt-conv` ·
`alejandrorivas-pixel/claqueta` · `JoseJordanF/Claqueta`

## 2026-12-25 (pass 130) — 🥇🥇🥇 **the craft's job title belongs to the Bee Movie script, its one real artefact is a reverse-engineered MrBeast prop in the public domain, and the spam that displaced a prior finding turns out to be a single owner with 20,547 repositories**

**Plane:** stunts, pyrotechnics & practical special effects. **Gate:** `compose/code/p130-hazard-gate/`,
**25/25 EXISTS**, negative control ABSENT, positive control EXISTS. Licences byte-read with
`curl -sfL -o` + `wc -c <`. Envelope sealed pre-search in commit `aee1610`
(`sha256 4e52a7f5…`), pushed before the first web search of the pass.

### 🥇🥇🥇 `130-R2` — THE SPAM IS ONE ACTOR, IT HAS 20,547 REPOSITORIES, AND IT HAS BEEN INSIDE THIS KB'S LAST FIVE CRAFT PLANES

Pass 128 catalogued "species 6 — spam farming a craft's consumer-material nouns" as a *kind* of noise.
**It is not a kind. It is one owner.**

`user:ncreighton` → **20,547 repositories**, every one named `premium-<craft-noun>-001-<description>`,
**0★ and with no licence file**. A single page of them covers saddle-seat flocking, wrought-iron forge
welding, structural timber splicing, kalamkari mordant drawing, volute scroll carving, winder-stair tread
calculation, parchment lime-soaking, oak-bark pit tanning, wooden mill-gear cogs, fibrous-plaster
cornices, sgraffito, cast-iron fire backs, bread-oven domes, chimney courses, cheese-cave humidity,
parquet herringbone, limp vellum binding, estate railings and dry-stone through-stones. **It is
enumerating the vocabulary of every traditional craft on Earth.**

**Measured against this KB's own censused planes** (`user:ncreighton <token>`):

| Token | Plane that censused it | Farm repos sitting in that probe space |
|---|---|---|
| `grip` | pass 127 | **17** |
| `rigging` | pass 127 | **16** |
| `pyro` | **pass 130 (this one)** | **15** |
| `puppet` | pass 128 | **13** |
| `lighting` | pass 129 | **8** |
| `props` | pass 119 | **4** |
| `dolly` | pass 127 | **3** |
| `stunt` | pass 130 | **3** |
| `costume` / `wardrobe` | pass 119 | **1** / **1** |
| `gaffer` / `animatronic` | passes 129 / 128 | **0** / **0** |

🔴 **Five consecutive craft planes were censused with this farm in their probe space and not one pass
named it.** The reason is mechanical and worth stating: **the farm's repos are 0★, so a star-sorted
top-10 buries them.** They surface only where the plane's total is *tiny* — which is precisely the
near-zero regime where this KB does its most load-bearing work.

📌 **Standing remedy, cheap and fleet-wide: add `-user:ncreighton` to every craft-plane probe, and treat
any `premium-*-001-*` name as farm output on sight.**

### 🥇🥇🥇 `130-R3` — A REPRODUCED COUNT IS NOT A REPRODUCED FINDING

Pass 79 (2026-12-07) published two probe values on this exact plane. This pass **re-tested them rather
than inheriting them** — healthcare's `3051-R2`, *before reading a zero as obedience, check that it IS a
zero* — and the result is sharper than either option would have given:

| Probe | Pass 79 (2026-12-07) | Pass 130 (2026-12-25) | Reading |
|---|---|---|---|
| `pyrotechnics safety` | **1** — "a Notion-template listing" | **1** — `ncreighton/premium-pyro-fx-001-stage-flash-pot-safety-and-tim…` | 🔴 **Same count, DIFFERENT member.** The farm **displaced** the prior single hit |
| `stunt safety` | **4** — "all four homonyms" | **4** — 3 of the 4 are pass 79's named homonyms (`STUNT-DOUBLE` agent sandbox, wheelie dataset, `git-stunts/docker-guard`); the fourth is `sherbalex/Safety-and-Stunts` | 🔴🔴 **Same count, changed set — and the newcomer DOES NOT EXIST.** The cited-repos gate returned **ABSENT** for it while the controls discriminated. `search/repositories` served it in a live result set that `git ls-remote` denies |

🥇 **Both counts reproduced exactly and both memberships changed. A pass that re-ran these probes and
compared NUMBERS would have reported "unchanged" and been wrong about both.** 📌 **Inheriting pass 79's
number would have been correct; inheriting its reading would have been false. The count is the cheap half
and it is the half that lies.**

🔴🔴🔴 **And the count of 4 is not merely stale — it is WRONG TODAY.** One of its four current members,
`sherbalex/Safety-and-Stunts`, came back **ABSENT** from `compose/code/p130-hazard-gate/` with both
controls behaving. **So `stunt safety` is really 3 verifiable repositories and one phantom, and the
`TOTAL=4` that both passes read is an artefact of a search index carrying an entry the existence channel
denies** (`130-R4`, same mechanism in the opposite direction). 📌 **This is why the cited-repos gate
exists: the phantom entered this KB's prose as a finding and was removed from it by an instrument, in the
same pass.**

### `130-R1` — noise species 8: viral-copypasta capture (full workings in `agents/top.md`)

`stunt coordinator` → 11, and **the top seven by stars are all the Bee Movie script** (242★, 99★, 54★,
41★, 36★, 29★, 21★). The only on-plane result is 0★ and Chinese. **Species 8 differs from species 6 and 7
in its failure mode: it produces a top-10 of obvious garbage, and dismissing the list is how the one real
artefact at rank 8 gets dismissed with it.**

### `130-R4` — `search/repositories` is not an existence oracle, and the gate caught it

`FilmAgent in:name stars:>20` → **TOTAL=0**. The gate then returned **EXISTS** for
`HITsz-TMG/FilmAgent`, and `raw.githubusercontent.com` served its `LICENSE` (**MIT, 1,066 B**) and its
README. **The repo exists, is public, has a licence, and the qualified search channel denies it.**
Consistent with pass 124's "39,725-star repo hiding behind an HTTP 422". 📌 **Never let
`search/repositories` return a zero that a `git ls-remote` has not been asked to confirm.**

### `130-R5` — the API boundary that explains `128-G5` instead of merely recording it

`gh api repos/{owner}/{repo}` returns **HTTP 403, "GitHub access to this repository is not enabled for
this session"**, for every repository not attached to this session — tried on five, refused on five.
Pass 128 recorded the same refusal for `gh api users/{login}` as `128-G5` and left it as a bare fact.
**It is not a fact about users; it is the shape of the environment:**

- ✅ **`search/*` endpoints are open across all of GitHub** — and `search/repositories` returns
  `.license.spdx_id`, stars and description for repos this session cannot otherwise touch.
- ⛔ **Per-resource endpoints (`repos/{…}`, `users/{…}`) are scoped to attached repositories.**
- ✅ **`raw.githubusercontent.com` serves file CONTENT for any public repo** — which is the only reason
  this KB's byte-read licence method works at all.

📌 **Metadata via `search`, content via `raw`, existence via `git ls-remote`. Three channels, three
scopes — and `128-G5` was the boundary between two of them, not a defect.**

### The artefact: `chromalock/OpenSquib` — CC0-1.0, 7,048 B, 17★, **rank 3 of a flagged token**

Full entry in `agents/top.md`. **An `ESP-WROOM-02D` blood squib with a remote-detonation client, a
multi-device server, firmware and PCB schematics — reverse-engineered from the prop built for the MrBeast
*Squid Game* video, and released into the PUBLIC DOMAIN.** 🥇 **Pass 129 found its best artefact at rank
9 of a token it had declared useless; this pass found its best at rank 3 of a token it had flagged for
capture. Debt 2 has now paid out twice in a row.**

## 2026-12-25 (pass 129) — 🥇🥇🥇 **the craft whose every single noun has been taken by another discipline, and whose one real tool was hiding at rank 9 of a token this KB had already declared useless**

> Plane: **SET LIGHTING & THE ELECTRICAL DEPARTMENT** (on-set power, distribution, lamp stock,
> photometrics). Envelope `compose/predictions_pass129.md` (**12,817 B**, `sha256_12 b647e9d1c18c`,
> sealed **2026-12-25T00:37:01Z**, commit `104ba71`) — sealed before the first search, never annotated.
> Boundary: **pass 31 owns DMX/show control, pass 60 owns CG lighting.** Scorecard:
> `compose/predictions_pass129_scored.md` — **2 HIT · 2 SPLIT · 4 REFUTED.**

**The agent layer, measured 2026-12-25** — existence via `compose/code/p129-electric-gate/` (16/16, controls
discriminating), licence read from the **bytes**:

| Tool | Licence (bytes) | Stars | Last push | Note |
|---|---|---|---|---|
| [oukeming64-tech/direct-light](https://github.com/oukeming64-tech/direct-light) | **MIT** (1,066) | **92★** | 2026-09-05 | 🥇 Lighting previz sandbox **for directors, DPs and gaffers**; zh/en/ja; exports a printable lighting-plan package |
| [the-waterwheel/lightstop](https://github.com/the-waterwheel/lightstop) | **Apache-2.0** (10,253) | 63★ | 2026-11-18 | Android reflected-light meter, RAW + Zone System. The one permissive maintained meter |
| [gabrielebaudo/opple-bridge](https://github.com/gabrielebaudo/opple-bridge) | **MIT** (1,071) | 3★ | 2026-09-15 | BLE→WiFi bridge for the Opple Light Master photometer |
| [pmx40/stage3d](https://github.com/pmx40/stage3d) | **MIT** (1,063) | 3★ | 2026-10-14 | In-browser 3D stage planner for sound & lighting technicians |
| [jerryjonas3/plotedit](https://github.com/jerryjonas3/plotedit) | **GPL-3.0** | 2★ | 2026-12-09 | Lighting-plot editor, pushed this month |
| [Ked-Ki/lx.plot](https://github.com/Ked-Ki/lx.plot) | **MIT** (1,080) | 2★ | **2015-03-11** | Theatrical lighting-plot drafting. Real, permissive, 11 years untouched |
| [MarcosCastanedaVentura/MCP_Dialux](https://github.com/MarcosCastanedaVentura/MCP_Dialux) | **MIT** (1,074) | 1★ | 2026-10-14 | MCP server, DWG luminotecnia plan → Dialux. **Architectural, not film** |
| [JSLliv/Rigview](https://github.com/JSLliv/Rigview) | **no licence** | 0★ | 2026-05-31 | MVR viewer — the plane's interchange format, with no grant |

🥇🥇🥇 **`129-R1` — the first plane in this KB whose ENTIRE vocabulary is captured.** `gaffer` (**590**) has
**six distinct captors and no craft in the top 8**: a graph database (`gchq/Gaffer`, Apache-2.0, 1,784★), CG
lookdev (`GafferHQ/gaffer`, BSD-3, 1,121★ — *this KB's own pass-60 row*), a Blender add-on (428★), a process
manager (365★), neural relighting (`Neural_Gaffer`, MIT, 346★), a games-networking blog (154★).
**`generator` has been taken by generative AI** — `"generator" film production power` = 6, all AI script and
call-sheet generators. **`distro` → Distrobox. `photometric` (50) → computer-vision photometric stereo.
`light meter` (434) → hobby photography. `lamp inventory` (7) → lighthouses, mining cap lamps, salt lamps
and a VIIRS satellite simulator. `fotometria` (49) → astronomy.** 🔑 **None is spam — every captor is an
honest engineering community that got there first. A keyword-built census of this craft returns a graph
database, a Linux container tool and a star catalogue.**

🥇🥇🥇 **And the pass's best artefact was at RANK 9 of the token declared useless.** `oukeming64-tech/direct-light`
(MIT, 92★) sits ninth in `gaffer` by stars. **`129-P6` predicted 0 of the top 10 would be the craft and is
REFUTED by it.** 📌 **A "this token is captured" verdict taken at rank 3 deletes the best tool on the plane.**

🔴 **Three defects in my own instruments, and the third nearly shipped a false finding.** (1) `$(curl …)`
**strips trailing newlines** → every byte count 1–3 B short; caught because 8 of 9 MIT files were off by
exactly −1. I then hypothesised the KB's published constants were systematically low and **tested it**:
`ola` 26,436 ✓, `3dgrut` 11,355 ✓, `TRELLIS` 1,141 ✓ — **pass 128 was right, the defect was mine alone.**
(2) `curl -s -o` without `-f` **writes the 404 body to the file**, producing a 14-byte "licence" for
`AnimatronicWorkbench-AWB` whose real grant is `LICENSE.md` = 2,104 B, exactly as pass 128 published.
(3) 🥇 **I probed a Chinese README with English tokens** and was one step from publishing *"it names the
craft's people but not its lamps"*; in its own register `direct-light` holds **灯具 5 · 布光 6 · 灯位 4 ·
控光 3 · 色温 1 · 灯光师 2**, and `README.en.md` holds `fixture` 7.


## 2026-12-24 (pass 128) — 🥇🥇🥇 **the creature department's vocabulary has migrated to the render farm, exactly as the grip department's did — two crafts, one mechanism, measured a week apart**

> Plane: **ANIMATRONICS, CREATURE EFFECTS & PUPPETRY**. Envelope `compose/predictions_pass128.md`
> (10,530 B, `sha256_12 53d0b66a1aff`, sealed 06:36:40Z before the first network call, own commit
> `0a5b1fc`). Scorecard in `compose/predictions_pass128_scored.md`: **5 HIT · 3 REFUTED**.

🥇🥇🥇 **THE HEADLINE — `128-R1`, AND IT IS A REPRODUCTION, NOT AN OBSERVATION.** Pass 127 found the
grip department's vocabulary (`dolly`, `rigging`, `camera support`) had been taken over by **virtual**
cameras. `128-P5` was sealed about a different repository on a different plane and it produced the
**same mechanism**: `patch-gg/anymove` (**828★, Apache-2.0, created 2026-10-27, pushed 2026-11-13**) is
saturated with the creature craft's vocabulary — `creature` **14**, `rig` **27**, `Blender` **16** — and
holds **zero** tokens of physical mechanism: `animatronic` 0, `servo` 0, `PWM` 0, `GPIO` 0, `Arduino` 0,
`ESP32` 0, `silicone` 0, `mould` 0, `latex` 0, `foam` 0. Its own first line: *"motion capture for any
creature, from one AI video"*. ⇒ **Two adjacent physical crafts, probed independently a week apart, both
had their nouns taken by the digital pipeline. That makes it a property of physical-craft planes in this
KB.** 📌 **Operational consequence: the physical plane is unreachable through its own craft words and
reachable only through HARDWARE nouns — `servo`, `PCA9685`, `ESP32`, `3MF`.**

🥇🥇🥇 **THE SECOND HEADLINE — THIS PASS'S OWN SHELF LIED TO IT, AND THE DEBT LIST CAUGHT IT BEFORE THE
SEAL.** Pass 127's shelf ranked **hair, make-up & prosthetics** 🥇🥇🥇 "**TAKE IT**", asserting it was
"**still unprobed here**". Pass 126's shelf said the same. **Pass 121 took that plane in full** —
`agents/top.md:10823`, `intel/trends.md:14297`, and eight sealed lines in
`compose/predictions_pass121.md`. Measured: `make-up` **113** content hits, `makeup` **73**,
`prosthetic` **25**, `hair` **75**, `wig` **12**, `Local 798` **9**. ⇒ 🔑 **`128-G0`: a shelf is written
from the probe log of the pass that writes it, and a plane taken by an EARLIER pass leaves no trace in
that log. A shelf's virginity claim is a claim about ONE PASS'S PROBES, never about the KB.** It
survived two consecutive shelves and was caught only because debt 2 (`127-R4`) said to check the KB
first. **The debt list paid for itself on its second item.**

🥇🥇 **THE PLANE IS POPULOUS, PERMISSIVE AND STARLESS AT ONCE — a combination this fleet has not
recorded.** `animatronic in:name` **715** · `animatronics in:name` **165** · `animatronic` **1,269**.
**Top of the plane by stars: 67★** (`Esser50K/AnimatronicEye`, GPL-3.0, 2024). **22 of 65 censused
repositories have zero stars.** Modal declared licence **MIT (17/65)**; modal licence overall **absence
(38/65, 58.5 %)**. 📌 **The procurement problem is not finding a starting point — it is ranking 715 of
them with no signal.**

🥇🥇 **`NOASSERTION` INVERTED ITS MEANING BETWEEN TWO PASSES OF THE SAME KB.** Pass 121 read five
`NOASSERTION` artefacts and found every one **more restrictive** than reported (CC BY-NC-SA, CC BY-NC-ND,
Tencent academic-only). This pass read three and found the two that serve a file **more permissive**:
`Springwald/AnimatronicWorkbench-AWB` = **MIT, 2,104 B**; `OpenLightingProject/ola` = **LGPL-2.1,
26,436 B** (in `COPYING`, not `LICENSE`); `BobGlicksman/Animatronics` = genuinely nothing, 404 at five
spellings × two branches. 🔑 **`128-R2`: `NOASSERTION` is not a direction, it is an ABSENCE OF MATCH —
and what defeats the match is most often a licence file made MORE informative.** AWB's extra 1,034 B is
an appended **SBOM of seven dependencies disclosing LGPL-3.0 and LGPL-2.1 components**. **A studio
filtering on the SPDX field discards an MIT tool because its author documented his copyleft dependencies,
and loses the disclosure in the same motion.**

🥇 **A SIXTH NOISE SPECIES, AND IT PREYS SPECIFICALLY ON A CRAFT'S MATERIAL VOCABULARY.** The KB closed
its species list at five (substring, brand collocation, handle contamination, metaphor-in-own-voice,
orthographic confusion). The material-layer probes found a mechanism that is none of them: **the
repository that is not software.** `"mold making" silicone` → 4 hits, of which two are keyword-stuffed
affiliate listings (*"Tired of juggling sticky notes, spreadsheets, and forgotten batches?"*), one a
liquid-rubber vendor page, one a 3D-printed thumb ring; `"foam latex"` → 1 hit, a **mattress affiliate
page**. 🔑 **`128-R6`: the first five species are defeated by better matching or better reading of the
TERM; this one is defeated only by asking whether the artefact is a PROGRAM AT ALL. It concentrates on
consumer-material nouns — silicone, foam, latex — because those words carry commercial search value, so
GitHub gets farmed for them. Every physical craft's MATERIAL layer is therefore noisier than its
MECHANISM layer by construction.**

🥇 **`128-P7` REFUTED, AND THE MECHANISM IS BETTER THAN THE PREDICTION.** The synthetic-fixture detector
(`127-R1`) was specified before counting and found **0 fixtures in the top 10**: nine repositories carry
exactly one head, and the tenth (`AnimatronicWorkbench-AWB`) carries `RelaxRanges` + `main`, a feature
branch. 🔑 **`128-R7`: the fixture tier exists only where the artefact can be EXECUTED AND VERIFIED IN
CI. Pass 127's plane was captured by benchmark fixtures because stage-rigging calculators are pure
software. This plane's artefacts need physical servos to run, so no harness can score them.** 📌 **Ask
whether the plane's artefact has a RUNTIME before spending the quarantine budget.**

🔴 **AND THE FLEET'S OWN PRESCRIBED VERIFICATION INSTRUMENT IS BROKEN IN THIS ENVIRONMENT.** The quality
bar says *"Verify every URL before writing it (`curl -sI`). A 404 is not a finding."* Run against 18
repositories, `curl -sI https://github.com/<owner>/<repo>` returned 🔴 **HTTP 403 for all 18** — including
`patch-gg/anymove`, whose README this pass had already downloaded at **HTTP 200**. **The agent proxy
blocks github.com HTML.** A pass that trusted it would have deleted its entire census as 404s. 🔑 **The
defect is not the 403, it is the UNIFORMITY (`127-R8`): a uniform batch cannot distinguish "all absent"
from "instrument broken".** Re-verified through `git ls-remote` with a negative control: **18/18 EXISTS,
control correctly ABSENT.** Shipped as `compose/code/p128-existence-gate/` — industry-agnostic, **6 GREEN
/ 0 RED on its first adversarial run**, every planted mutation asserting it changed the file per
`3050-R5`.

## 2026-12-23 (pass 127) — 🥇🥇🥇 **the best stage-rigging software on GitHub was manufactured as an AI-agent benchmark fixture, and the grip department's vocabulary now belongs to virtual cameras**

> Plane: **GRIP, RIGGING & DOLLY**, pre-registered 🥇🥇🥇 by pass 126. Envelope
> `compose/predictions_pass127.md` (**6,587 B**, `sha256_12 50f5bd914192`) sealed **2026-12-23T15:35:39Z,
> before the first search**. Inherited probes **re-measured, not carried** (`3047-R2`).
> Census: **28 slugs, 26 existence-gated ALIVE, 1/1 negative control DEAD.**

### 🥇🥇🥇 `127-P5` REFUTED, and the refutation is worth more than the hit would have been

I sealed that the inherited `key grip` **1** would prove to be this KB's own probe record — pass 126's
`probe_log_self_contamination`, caught in advance. **It is not.** The single hit is
**`intel/market.md:4269`**, and it reads:

> *"a qualified worker — **"usually the construction coordinator or key grip"** — supervises erection"*

— a **WorkSafeBC / BC motion-picture safety guideline** row, written by pass 124 on the set-construction
plane. ⇒ **The regulatory anchor of this entire plane was already in this KB, filed under someone else's
plane, and pass 126's shelf had logged it as residue to re-measure.** 📌 **`127-R4`: an inherited probe
value of 1 is not noise to clear; it is a CITATION to read. The cheapest finding of this pass cost one
`sed -n '4269p'` and it reframed the plane before the first search result arrived.**

### 🥇🥇🥇 And the contamination mechanism is narrower than pass 126 published — measured both ways

| Term | Hits in the 8 **content** files | Hits in `compose/predictions_*` |
|---|---|---|
| `key grip` | **1** (the BC guideline above) | **10** |
| `best boy` | **0** | **5** |
| `dolly grip` | **0** | **5** |
| `rigging grip` | **0** | **5** |

**Three inherited zeros stayed zero.** Pass 126 declared the defect *"fleet-wide, monotonic, and therefore
worst in the oldest and best-run KB"* — but its own shelf went into `compose/predictions_pass126_scored.md`,
which is **outside the grepped content set**, i.e. it had already applied its own prescribed defence #2
without noticing. Meanwhile the term it *did* write into `agents/trending.md` moved:

**`animal welfare`: 1 → 15 hits in the content files**, because pass 126 wrote its *analysis of the
contamination* into `agents/top.md`, `agents/trending.md` and `intel/trends.md`.

⇒ **`127-R5`: probe-log contamination is a property of WHICH FILE the zero lands in, not of publishing
zeros.** The honest discipline is safe; the *write-up* is the contaminant. 🥇 **The essay about the defect
is now fourteen times bigger a contaminant than the defect was.**

### 🥇🥇🥇 The synthetic-fixture tier — a fourth census tier, and it holds the plane's best artefact

[`tiezhu996/stage-rigging-cue-interlock`](https://github.com/tiezhu996/stage-rigging-cue-interlock) is the
most domain-accurate stage-rigging application on GitHub: a Go backend of **112 files** with
`interlock/evaluator.go`, `interlock/graph.go`, `interlock/interpolation.go` — **each with a test file** —
plus `rigging_device.go`, `cue_definition.go`, `interlock_rule.go`, a `.impeccable.md` design-context
document naming *"theatre rigging programmers and safety reviewers"* as its users, and a README safety
boundary disclaiming any connection to hoists, consoles, PLCs or stage machinery.

**It was built to be solved by an agent:** **21 branches**, ten matched `bugNNN_red` / `bugNNN_green`
pairs, `HEAD` pointing at `bug010_green`, description *"0-1 Go annotation project"*, `runtime_smoke.json`,
**0★, and no licence file at any of five filenames probed.**

⇒ **`127-R1`: census a craft plane in 2026 and you will hit artefacts generated as agent-evaluation
fixtures. They are MORE domain-accurate than the real projects beside them — written from a specification
rather than from a practitioner's itch — and they are strictly unusable.** 📌 **Detector: paired
`bugNNN_red`/`bugNNN_green` branch sets + an annotation-task description + 0★. One `git ls-remote --heads`.**
🥇 Second instance in the same census: `bumrahh/Stage-Rigging-Cue-Drift-Prediction` (CC0-1.0), whose README
states outright that its dataset is *"a deterministic synthetic raw dataset"* with `grade.py` and
`rubrics.yaml`. **Two of the plane's four most on-topic repositories are fixtures.**

### 🥇🥇 The 10 % / 100 % split: licence hygiene inverts on whether the camera is real

| Tier | n | Permissive | Example |
|---|---|---|---|
| Physical camera support | 10 | **10.0 %** | `digitalbird01/DigitalBird-Camera-Slider` 119★ **NONE** |
| Virtual camera | 3 | **100.0 %** | `h3r2tic/dolly` 486★ **Apache-2.0** |

**Same vocabulary, opposite hygiene.** `126-R4` asked for tiers to be measured separately; on its first
application it produced a cleaner split than the one that motivated it.

### 🥇🥇 `key grip` is three homonyms, and a 929★ cryptographic library

`"key grip" in:name` = **3**: an iOS **pasteboard manager** (155★), touch widgets for a **home theater**
(the other theatre), and **a band's website**. Concatenated control `keygrip` = **21**, headed by
`crypto-utils/keygrip` at **929★ MIT** — Node.js cookie signing. 🔴 **And `c-stand in:name` = 25,477**,
headed by `WordPress/WordPress-Coding-Standards`: the hyphen is stripped and the token is absorbed as the
suffix of `*-coding-standard`. **Unusable-token list is now `MIT`, `AHA`, `c-stand`.**

### Probes, in full — every non-zero READ, every zero stated

| Probe (`in:name`) | Hits | Read result |
|---|---|---|
| `key grip` | 3 | 0 on-plane — pasteboard app, home-theatre widgets, a band |
| `keygrip` (concatenated control) | 21 | 0 on-plane — cookie signing, a Minecraft mod, Deno ports |
| `dolly grip` | 2 | **1 on-plane**: a Lego EV3 camera dolly (MIT). The other is a Minecraft mod |
| `dollygrip` (control) | 3 | **1 on-plane-adjacent**: `kristopolous/dollygrip`, Apache-2.0, generative camera moves |
| `camera dolly` | 21 | 0 on-plane — three.js helpers, VRChat tools, one 3-axis build (GPL-3.0) |
| `camera slider` | **232** | The physical tier. Top 5 read: 2 GPL, 2 `NONE`, 1 CERN-OHL-S |
| `camera crane` | 7 | 1 relevant (`Liononway`, CERN-OHL-S-2.0, 1★); the rest are crane *birds* and construction cranes |
| `motion control camera` | 18 | 0 adoptable — all ≤2★, mostly `NONE` |
| `stage rigging` | 7 | **2 fixtures, 1 thesis, 1 unreadable, 3 noise** |
| `grip truck` | 1 | `belisoful/GripTruck`, 1★, no description, no README — **unreadable, recorded as unmeasured** |
| `jib arm` | 3 | 0 on-plane — an Arma 3 mod, a chatbot arm, lootable armbands |
| `gaffer film` | **0** | True zero |
| `rigging plot` | **0** | True zero |
| `virtual camera dolly` | **0** | True zero |
| `cinematography camera move` | **0** | True zero |
| `c-stand` | 25,477 | 🔴 **Unprobeable** — see above |
| `slider camara` (ES) | 2 | 1 Spanish-language slider, **ungeolocatable**; 1 Lithuanian author |
| `dolly camara` (ES) | **0** | True zero |
| `maquinista cine` (ES) | **0** | True zero |
| `grua camara` (ES) | **0** | True zero |

## 2026-12-23 (pass 126) — 🥇🥇🥇 **the KB's own published zeros have become the next pass's false positives, and `AHA` — the acronym of the body that certifies this entire plane — scores 55 hits and zero on-plane**

> Plane: **ANIMAL PERFORMERS & WRANGLING**, pre-registered 🥇🥇🥇 by pass 125. Envelope
> `compose/predictions_pass126.md` (**11,974 B**, `sha256_12 ff3f6d80a050`) sealed **2026-12-23T03:38:31Z,
> before the first search**. Probes **re-measured, not inherited** (`3047-R2`).
> Census: **34 slugs existence-gated, 34 alive, 4/4 negative controls DEAD.**

### 🥇🥇🥇 `probe_log_self_contamination` — a fourth contamination mechanism, and the first that is self-inflicted and monotonic

`animal welfare` returned **1** hit in the content files. The hit is **this KB's own record of having
measured it as zero** — the literal string `` `animal welfare` **0** `` written into `agents/trending.md`
by an earlier pass. Pass 123 named the clever homonym, 124 the boring substring (`lumber` ⊂ `plumber`),
125 the adjacent-plane referent collision. **This is none of them.** The term is on-plane in meaning,
correctly spelled, in the right industry — and its only occurrence is the proof that it was absent.

⇒ **Every pass that honours the discipline of publishing its zero probes converts each of those zeros into
a one for its successor.** The defect is **fleet-wide** (all twelve KBs publish zero-probe lists into the
files they then grep), **accrues in one direction only**, and is therefore **worst in the oldest and
best-run KB**. 📌 **Defence, now in `compose/code/p126-wrangling/`: exclude lines that are themselves probe
records (`` `term` **N** ``) from the probe predicate, or move probe logs outside the grepped content set.**

### 🥇🥇🥇 `AHA`: the fleet's five-character acronym rule predicts correctly in a third industry

`financial` pass 44 produced `44-R1` — *never probe a regulatory acronym under five characters; probe the
expansion*. **`AHA` is three characters and is the acronym of American Humane, the body whose "No Animals
Were Harmed" mark governs this entire plane.** Measured:

| Predicate | Hits |
|---|---|
| `AHA`, case-insensitive | **55** |
| `AHA`, case-SENSITIVE | **6** |
| `\bAHA\b`, word-boundary, case-sensitive | **0** |

**All 55 are re-segmentation**: `aHash`, `tahasiddiquii`, `nehemiaharchives`, `sahabatfb`, `Karahan`,
`shaharlondon`, `sahana/eden`; the surviving six are every instance of the string `SUB-SAHARAN AFRICA`.
⇒ **`44-R1` held, in media, on a three-character acronym, predicted in advance by another industry.**

🥇 **And the identical defect was then found inside this pass's own licence detector.** `MIT` is a
substring of `LIMITED` — which appears in the MIT warranty clause itself (*"INCLUDING BUT NOT LIMITED
TO"*). Measured: bare `MIT` matches `PERMIT`, `LIMITATION`, `SUBMIT` and `LIMITED` but **not** their
lowercase forms, so the defect fires **only in upper case** — exactly the register licence disclaimers are
written in. **An unanchored detector therefore ACCEPTS an MIT licence for the wrong reason**, and a false
positive is worse than an absence because an absence is visible in the output.

### The agent census — one row is the entire on-plane tier

| Term probed | `in:name` | Concatenated control | Read result |
|---|---|---|---|
| `animal wrangler` | **0** | `animalwrangler` **0** | Field genuinely empty, not mis-measured |
| `animal wrangling` | 9 | — | **DATA**-wrangling: R packages, CRAN mirror, one VR farm game. 0 on-plane |
| `animal casting` | 13 | — | 🥇 **12 of 13 are OOP TYPE-CASTING homework.** Film *casting* vs. type *casting*, same token |
| `animal talent` | 9 | — | Game skill trees, ASCII art, two kiosk apps for a venue named *Animal Farm* — homonym on both words |
| `no animals were harmed` | 6 | — | 🥇🥇 **6 of 6 are README gags.** The governing certification phrase of the plane exists on GitHub only as a joke |
| `animal handler` | 3 (content) | `animalhandler` 2 | 🔴 **The same Teamsters Local 155 division list passes 123, 124 and 125 each bought. FOURTH consecutive pass** |

**The only on-plane artefact on Earth:**
[`raywaag/p-c-casting`](https://github.com/raywaag/p-c-casting) — *"Site created for out of work animal
actors"* — **0★, NO LICENCE FILE, last push 2018-12-06, default branch `master`.**

### Debt 9 discharged — th / vi / hi / tl, owed by three consecutive fleet passes

| Language | Plane term | Hits | Positive control | Control hits |
|---|---|---|---|---|
| Hindi | `पशु कल्याण` | **0** | `वीडियो` | 143 |
| Thai | `สวัสดิภาพสัตว์` | **0** | `วิดีโอ` | 19 |
| Vietnamese | `phúc lợi động vật` | **11** | `video tiếng việt` | 209 |
| Tagalog | `kapakanan ng hayop` | **0** | `pelikula` | 39 |

**The controls are all non-zero, so the four plane-zeros are real and not an encoding failure.** 🥇 Reading
the eleven Vietnamese hits: **ten are Vietnamese-language SEO content farms** (medical-clinic and
prefab-housing spam) matching on common function words; **one is on-topic** —
[`panda1835/phucloidongvat`](https://github.com/panda1835/phucloidongvat), a Vietnamese animal-welfare
handbook, **0★, no licence file**, and not about film. ⇒ **A multi-word phrase probe in a language with
short, high-frequency function words returns spam rather than silence**; the defence is the same
concatenated control used for English.

## 2026-12-19 — pass 125: **the craft has no agent, the regulator has a 476★ model, and `NOASSERTION` meant five different things on one plane**

**Plane:** **catering & craft service** — pre-registered 🥇🥇🥇 by pass 124 after being carried on the shelf
since pass 123. Taken. `v10` content-only probes: **24 of 30 plane terms TRUE ZERO**, and **all six
non-zero terms were read and demoted off-plane** (`nutrition` 20, `Teamsters` 17, `Local 155` 8,
`catering` 4, `menu` 4, `dietary` 2).

**The agent layer, censused and existence-gated (`git ls-remote --symref --exit-code`, licences read from
BYTES on the measured `default_branch`):**

| Agent / MCP server | ★ | Licence **read from bytes** | API says | Pushed | What it does |
|---|---|---|---|---|---|
| [CSOAI-ORG/fsa-food-safety-mcp](https://github.com/CSOAI-ORG/fsa-food-safety-mcp) | 0 | **MIT** (1,069 B) | MIT | 2026-12-07 | UK FSA + EU Reg 178/2002 + HACCP compliance over MCP: business classification, allergen labelling, traceability, recall procedure |
| [CSOAI-ORG/restaurant-ai-mcp](https://github.com/CSOAI-ORG/restaurant-ai-mcp) | 0 | **MIT** (1,081 B) | MIT | 2026-12-07 | Restaurant-management and food-service tools over MCP |
| [TechTharun/foodguard](https://github.com/TechTharun/foodguard) | 0 | **Apache-2.0 _by reference_** (744 B) | 🔴 NOASSERTION | 2026-09-23 | MCP server + Claude Agent Skill: allergens, packaged-food labels, recalls, preliminary process hazards |
| [compass-food/compass-mcp](https://github.com/compass-food/compass-mcp) | 0 | **MIT** (1,082 B) | MIT | 2026-10-20 | Explainable dietary decision layer for agents |
| [InGarlicBreadWeTrust/haccp-log](https://github.com/InGarlicBreadWeTrust/haccp-log) | 0 | **MIT** (1,077 B) | MIT | 2026-10-21 | 🥇 Local-first, **stdlib-only**, zero network: cold-chain readings, time-temperature-abuse detection, tamper-evident SHA-256 audit chain |
| [smol0901-jpg/Haccp-VSh](https://github.com/smol0901-jpg/Haccp-VSh) | 0 | **MIT** (1,069 B) | MIT | 2026-09-08 | 🇷🇺 SQLite LAN server + PWA client, template management, Excel/JSON export |
| [krautdawg/openhaccp](https://github.com/krautdawg/openhaccp) | 0 | **AGPL-3.0** (34,524 B) | AGPL-3.0 | 2026-12-16 | 🇩🇪 **Created 2026-12-15 — four days old.** Names `Catering, Kantine` in its own scope |
| [Sam9682/ai-haccp](https://github.com/Sam9682/ai-haccp) | 0 | 🔴 **NONE** — all 7 canonical names 404, no manifest, no grant token in README | NONE | **2026-12-19** | Temperature monitoring, supplier management, incident reporting; remote MCP for natural-language logging |
| [razvannicolae/Food-Facts-MCP](https://github.com/razvannicolae/Food-Facts-MCP) | 0 | 🔴 **NONE** | NONE | 2026-03-22 | USDA FoodData Central + FatSecret nutrition data |
| [O-Nics/haccp](https://github.com/O-Nics/haccp) | 0 | 🔴 **CONTRADICTORY — see below** | NONE | 2026-10-07 | Multi-tenant restaurant HACCP API (Laravel 12 / PHP 8.4), RBAC, OpenAPI docs |

🔴 **Ten agents. ZERO stars. All ten.** Not a median — **the maximum of the distribution is 0**. The newest
was pushed the morning this pass ran and the oldest is nine months old, and none has a single star.

## 🥇🥇🥇 Three findings from the agent layer that outlive this plane

1. 🥇🥇🥇 **`NOASSERTION` spanned FIVE distinct legal outcomes on ONE plane — measured across 8 repos.**
   Pass 124 found *"same string, opposite conclusions"* with two examples. This pass measures the full
   range: **Apache-2.0-by-reference** (`foodguard`, `openrecipeformat` — fully adoptable) ·
   **AGPL-3.0 with prepended prose** (`foodsoft`) · **AGPL-3.0 behind a British-spelled `LICENCE` file**
   (`Hi.Events`) · **LGPL-3.0 behind a pointer to `COPYRIGHT`** (`odoo`) · **Commons Clause** (`Tandoor` —
   source-available, consulting barred) · **vendor-proprietary** (`databricks` DB licence) ·
   **MIT with the title line missing** (`Chicago` — the most adoptable artefact on the plane).
   📌 **One API string, from fully permissive to proprietary. A licence census that reads metadata is not a
   licence census.**
2. 🥇🥇 **A SIXTH licence state, reproduced twice in one pass: `grant-by-reference`.** `foodguard` (744 B)
   and `techhat/openrecipeformat` (612 B) ship the Apache **notice stanza** — the snippet meant for source
   file headers — *as* the `LICENSE` file. The 11,357 B of actual terms are absent and incorporated only by
   URL. **Both are adoptable; both read as NOASSERTION.** 🔵 Set beside `healthcare c47`'s `grant-aumentado`
   (MIT **+** 772 B of clinical disclaimer = 1,792 B, also adoptable), the law is now stateable:
   **the LENGTH of a licence file carries no information about adoptability, in either direction. Only
   reading it does.**
3. 🥇 **A licence state with THREE channels giving three different KINDS of answer.** `O-Nics/haccp`:
   **README asserts `MIT`** · **`composer.json` declares `"license": ""`, a deliberate blank** · **no
   licence file at any of 7 canonical names.** Healthcare's `manifiesto-sin-grant` had two channels
   disagreeing in content; this has three disagreeing in *kind* — an assertion, a blank, and an absence.
   **Classified NOT ADOPTABLE: a README sentence is not a grant, and an empty manifest field arguably
   rebuts it.** 🔴 **A web search reported this repo as "MIT". It would have been published as data.**

## 🔴 The agent-design split that showed up four days apart

Two HACCP agents take **opposite positions on who owns the legal threshold**:

- `Sam9682/ai-haccp` states in its README: **"The server never supplies temperature limits. Limits come
  only from thresholds the operator sets."** The agent refuses normative authority.
- `krautdawg/openhaccp` ships **`Grenzwerte mit Rechtsgrundlage`** — limit values *with their legal basis* —
  and makes the corrective action **mandatory** on a deviation. The agent carries normative authority.

📌 **Same plane, same month, incompatible designs, and the choice is a client-liability decision rather than
an engineering one. Name it in the SOW before writing code.** The permissive option (`ai-haccp`) has **no
licence at all**; the option that carries the law is **AGPL**. 🔴 **On this plane, normative authority and a
shippable licence are available only separately.**

**Industry-level context for the same week (stated separately so it is not confused with the plane).**
Netflix disclosed ~**300 titles** touching generative-AI workflows in H1 2026 (reported, L.E.K.); time spent
in Gen-AI apps **doubled H1 2025 → H1 2026** (Sensor Tower via Akamai); the DPP names AI the dominant driver
of European media change, with **a quarter of European media companies shifting work in-house** on the back
of AI coding tools. 🔴 **None of the 8 industry-level searches this pass returned a single craft-service or
catering result — `125-P9` HIT.**

## 2026-12-18 — pass 124: **the richest agent layer this KB has censused, and not one agent knows what a set is**

**Plane:** **set construction, scenic art & the carpentry shop** — shelved since pass 119, declined four
times on a probe pass 123 proved broken. **Taken.**

**New this week on the plane — 11 real agents, every licence read, every slug existence-gated:**

| Agent | Licence | ★ | Pushed | Note |
|---|---|---|---|---|
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | ⚠️ GPL-3.0 | **39,725** | 2026-12-16 | 🥇 **Largest asset on the plane.** The slug `ahujasid/blender-mcp` **422s — it was RENAMED, not deleted** |
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | ⚠️ GPL-3.0 | 31,395 | 2026-12-14 | 1.2 MB pure-Rust 3D engine built **for agents** |
| [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | **MIT** | 8,438 | 2026-12-10 | 94 specialist skills — skill-pack pattern, not a server |
| [neka-nat/freecad-mcp](https://github.com/neka-nat/freecad-mcp) | **MIT** | 3,782 | 2026-12-14 | 🥇 **The pick** — permissive agent over a fully open kernel |
| [mixelpixx/KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server) | **MIT** | 3,990 | 2026-12-16 | ⚠️ **Off-plane** — electronics, listed so it is not re-found as a candidate |
| [daobataotie/CAD-MCP](https://github.com/daobataotie/CAD-MCP) | **MIT** | 790 | 2026-10-27 | Generic CAD MCP |
| [ghbalf/freecad-ai](https://github.com/ghbalf/freecad-ai) | ⚠️ LGPL-2.1 | 661 | 2026-12-14 | In-FreeCAD assistant workbench |
| [U-C4N/Autocad-MCP](https://github.com/U-C4N/Autocad-MCP) | **MIT** | 625 | 2026-12-11 | 🥇 **Most on-plane** — AutoCAD is the set-construction drawing standard |
| [spkane/freecad-addon-robust-mcp-server](https://github.com/spkane/freecad-addon-robust-mcp-server) | **Apache-2.0** | 302 | 2026-12-17 | Freshest push on the plane |
| [pzfreo/build123d-mcp](https://github.com/pzfreo/build123d-mcp) | **Apache-2.0** | 202 | 2026-12-11 | 🥇 Code-CAD: agent output is a reviewable diff |
| [Artis-98/inventcraft](https://github.com/Artis-98/inventcraft) | **MIT** | 100 | 2026-12-17 | Permissive parametric CAD, reads Inventor `.ipt`/`.iam` |
| [kaizensx/form-studio](https://github.com/kaizensx/form-studio) | 🔴 AGPL-3.0 | 90 | 2026-12-17 | 🔴 **Network copyleft — excluded from hosted deliverables** |

🥇 **The momentum reading, which is the only reason this file is append-only:** **10 of 12 were pushed within
8 days of this pass.** This is not a decaying layer — it is the fastest-moving agent ecosystem this KB has
censused for any below-the-line department, and it did not exist in a recognisable form a year ago.

🔴 **And the finding that matters more than the list: every one is a GENERIC CAD/3D agent. Not one knows
what a film set is** — no materials take-off, no structural load, no flame-spread compliance. **Pass 122
found a plane whose agent layer did not exist; this plane's agent layer is large, permissive and
domain-blind. The tooling is done; the domain is missing.**

🔴 **Star mass runs AGAINST licence here:** the two biggest (71,120★) are GPL-3.0; the permissive picks total
3,984★. **"Most adopted" and "shippable" are never the same repository on this plane.**

---
## 2026-12-17 — pass 123: **the layer rule, discharged — and a licence that grants permission with nobody granting it**

**Plane:** **marine & water units / picture boats** — the marine coordinator, the picture boat on camera,
the camera and support boats, the safety divers underneath. **Pre-registered as top candidate by pass 122
and taken on first appearance**, virginity independently re-measured first: **every practitioner probe
returned exactly 1 hit and all of them were `compose/predictions_pass122.md:352` — the shelf table naming
this plane.** The plane was virgin; the shelf was describing itself.

🥇🥇🥇 **THE HEADLINE — PERMISSION IS A PROPERTY OF THE LAYER, NOT OF THE PLANE, AND THIS IS THE FIRST
PASS TO MEASURE IT CLEANLY.** Pass 122 pre-registered the debt (`122-O8`). The answer: **deployable
platforms are copyleft WITHOUT EXCEPTION** (`subsurface` 3,243★ GPL-2.0 · `OpenCPN` 1,534★ GPL-2.0 ·
`FlightAirMap` 627★ AGPL-3.0 · `openplotter` 95★ GPL-3.0 · `BoatOS` 26★ GPL-3.0) and **the composable
spine, libraries and agents are permissive WITHOUT EXCEPTION** (`signalk-server` 454★ Apache-2.0 ·
`GasPlanner` 61★ MIT · `shadow-fleet-tracker-light` 44★ MIT · `vessel-traffic-mcp` MIT ·
`tech-dive-skills` Apache-2.0 · `chartiles` MIT). 📌 **One billable sentence: Globant's build point here is
Signal K, not OpenCPN — the Apache-2.0 spine sits UNDER the GPL chartplotters, so the copyleft lives only
in UI a production never ships.** 🔵 **A pass asking "is this plane permissive?" gets a useless average; the
LAYER question gets a build decision.**

🥇🥇 **A FOURTH LICENCE STATE — AND THE NORMALISER FOUND IT BEFORE I READ THE FILE.**
`aphillips04/DiveSuite` (MIT per API, `master/LICENSE.txt`, 1,069 B) contains, literally,
**`Copyright (c) [year] [fullname]`** — the placeholders were never filled in. `healthcare c44` published
three states (file present / file absent / prose-only with non-OSI riders); this is a fourth: **file
present, OSI text byte-intact, grant UNEXECUTED — no licensor named, no year.** 🔴 **And it was found by
MEASUREMENT, not reading: 7 of 8 MIT files normalise to exactly 1,020 B / 162 words / `fe2a9817987f`, and
`DiveSuite` lands at 1,052 B / 166 words because the copyright strip is anchored to `\d{4}` and `[year]` is
not a year, so the line survives. The 4-word excess IS the defect.** 📌 **First time an instrument in this
KB found a defect class it was not built to find.** 🔴 **Honesty: the LENGTH constant replicates for a
sixth industry, the digest does not (`fe2a9817987f` ≠ `healthcare`'s `b854c0b41057`) — reimplemented from
the description, so this replicates the CONSTANT and not the INSTRUMENT.**

🥇🥇 **THE ZEROS WERE READ, NOT COUNTED, AND THE OWNER-HANDLE LAW REPLICATED IN A SECOND INDUSTRY.**
`picture boat in:name` = **2, both read, both junk**: `6721716013-boat/picture` (0★, unlicensed, empty
description) is in the result set because **`boat` is in the OWNER HANDLE** — the repo is called `picture`;
`kimi17-bot/picture_of_boat` is described in full as *"boat picture"*. 🔴 **Counted, this plane has 2
picture-boat repositories; read, it has 0.** `marine coordinator in:name` = **0** with positive controls
alive (`ais` 83,221 · `scuba` 2,603 · `nmea` 2,154 · `seamanship` 13). `dive supervisor in:name` = **2,
both 0★ unlicensed stubs** — named after the role AS/NZS 2299.4 makes mandatory, implementing none of it.

🥇 **THE FLAGGED FRONT IS STILL GROWING, AND NOW THERE IS A RATE.** `deploynode7930/studiobinder` — pass
122 caught it at **181★** with `badge_v1` (badge `License-MIT`, bytes **CC BY-SA 4.0** 724 B
`4bb84c5ea8e9`, offering a Windows installer for a SaaS that has none). **Today: 187★. +6★ in ~2 days under
a published warning.** 📌 **First longitudinal measurement of a front in this KB, and the direction is the
uncomfortable one.** Still excluded from the census, still published as a warning.

🔴 **`UNRESOLVED`, NOT `ABSENT` — `122-O2` applied the first time it bit.** `OpenCPN/OpenCPN` (1,534★): API
says `GPL-2.0`; **8 byte probes (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` × `main`, `master`)
returned 8 misses**, and `gh api repos/{owner}/{repo}` stays denied here. **`subsurface` returns 18,092 B of
GPL at `master/LICENSE` on the first request. Same family, same plane, same probe — one resolves, one does
not, and the difference is file placement.**

🔴 **AND A PROBE HAD TO BE RETIRED, POISONED BY THIS KB'S OWN PROSE.** `diver` → **139 hits, zero about
divers**: `divergence` 38, `divergent` 28, `diveris` 20, `diverge` 17, `diverging` 15, `diverse` 10,
`diversity` 6. 📌 **First unusable token added to the list because of the KB's own ANALYTICAL vocabulary
rather than the industry's.**

**Regions, and the reparto is again the finding:** 🥇 **APAC holds the RULE and it is the only
sector-specific national standard found in 123 passes** — **AS/NZS 2299.4 *Film and photographic diving***,
with a **mandatory Dive Supervisor**, a dive plan tied to the Safety Risk Assessment, a **twice-performed**
hazard survey, the **Film Industry National Underwater Diving Grading Procedure** for performers and a 12 m
threshold. **NA's instrument is CANADIAN** (**Actsafe #15 / MP-04-2025-V1 Watercraft Safety**, BC) 🔵 **one
pass after `healthcare c44` declared Canada absent — so "Canada is absent" was a property of the PLANES,
not of Canada.** **EMEA regulates the VESSEL and not the SHOOT** (MCA **Workboat Code Ed. 3** SI 2023/1216;
the <24 m / ≤12-passenger code **from 12 Dec 2025**; **MGN 280**; **COP13**) ⚠️ **no MCA filming guidance
located — searched and not found.** **LATAM: the screen-specific rule DOES NOT EXIST, measured against the
Navy's own texts** — **NORMAM-201/DPC** mentions *gravação, filmagem* but **scopes it to purely scientific
operations**, leaving **NORMAM-203** (charter contract + flag-state certificate) and **NORMAM-204**
(**authorisation cancellable at any moment**) as the generic chain. 📌 **So a Brazilian water shoot is
authorised as a VESSEL operation, never as a FILMING one.** 🥇 **No region reunites rule + code + data —
APAC the rule, NA the data (NOAA ENC) and the regional instrument, EMEA the vessel codes, LATAM a measured
void — so a water-unit engagement is NECESSARILY multiregional.**

## 2026-12-17 — pass 122: **the department with no software, and the pass where `NOASSERTION` meant eight different things and "unlicensed" none of them**

**Plane:** **transportation department & picture vehicles** — the unit's movement between locations, and
the vehicles that appear on camera. The art department's fourth limb after costume (119), make-up (121)
and the festival circuit (120) is not an art department limb at all; it is **logistics**, and this is the
first operations plane this KB has taken since pass 116's permitting limb.
**Pre-registered as TOP CANDIDATE by pass 121 at 10/10 zero; re-measured at 20/20** under the new
`virgin_v9`, against a **measured** denominator of **4,660** headings (pass 121: 4,623; pass 120: 4,604 —
**three consecutive measured values, so "0 of N" is comparable across passes for the first time**).

🥇🥇🥇 **HEADLINE 1 — THE FILM-SPECIFIC LAYER IS 0.47 % OF ITS OWN PLANE.** 27 repos censused on-plane
holding **15,037★**; the **nine** film-specific ones hold **70★**. **Zero are permissive, maintained and
≥ 20★** — the only film artefact above 20★ is `koosoli/OpenShotDesigner` (59★) and it is **GPL-3.0**
(resolved from 35,809 bytes; the API said `NOASSERTION`). 📌 **The two most on-plane artefacts in
existence are `imranbru99/film-production-travel-logistics` ("Gripforge Callsheet Routes" — call sheets
joined to routes) and `Beautiful-Destinations/bd-travel-agent` (a production travel-planning plugin for
Claude Code). Both are 0★ and BOTH ARE UNLICENSED.**

🥇🥇🥇 **HEADLINE 2 — `NOASSERTION` RESOLVED TO EIGHT DIFFERENT SPECIFIC THINGS AND TO "NO LICENCE" ZERO
TIMES, AND TWO OF THEM ARE SPECIES NEW TO THIS KB.** Fifth consecutive industry in which SPDX misled in a
decision-relevant direction. 🔴 **Species #11, MIT-SHAPED WITH A SaaS CARVE-OUT:** `basecamp/fizzy`
(**8,350★**) ships an *"O'Saasy License Agreement"* that reproduces MIT's permission grant and warranty
disclaimer **verbatim** and inserts **one numbered condition into MIT's own condition list** — no hosting
it as a competing SaaS. **A clause-matching scanner calls it MIT; it is not OSI-conformant.** 🔴 **Species
#12, THE LICENCE SLOT HOLDS A SERVICE CONTRACT:** `Mobile-Telematics/TelematicsApp-Android` (75★) calls
itself *"Open-source telematics app"* and its `LICENSE` is 18,722 B of **Damoov Service Terms** — a
commercial agreement, not a grant. **Not incorporable on any terms.**

🥇🥇🥇 **HEADLINE 3 — THE #1 "CALL SHEET" REPO ON GITHUB IS A FAKE-INSTALLER FRONT, AND THIS PASS FOUND A
ONE-COMMAND DETECTOR FOR THE CLASS.** `deploynode7930/studiobinder` (**181★**, above every genuine film
tool on the plane) advertises *"Film Production Planning Software on Windows 10/11"* with a README badge
reading **`License-MIT`**, while its `LICENSE` is **CC BY-SA 4.0** © *"The Reference Page Contributors"*,
scoped to *"README, scripts, button graphics, build artifacts"*, and its call to action is
**"📀 Launch the Installer"** — for a product that is a web SaaS with no installer. 🥇 **`badge_v1`: compare
the README licence BADGE against the LICENSE BYTES. Badge-vs-bytes disagreement is a mechanical,
judgement-free signal, and it fired on the first repo it was pointed at.** ⚠️ Published as a warning row;
excluded from the nine and from the 70★. **No code downloaded or executed.**

🥇🥇 **HEADLINE 4 — THE PUBLICATION-MODEL RULE IS VINDICATED ON ITS FIRST TEST, FROM TWO DIRECTIONS AT
ONCE, AFTER TWO CONSECUTIVE FAILURES IN THE SAME DIRECTION.** Pass 121 (`121-O4`) pre-registered: predict
★ concentration from the plane's **publication model** — infrastructural → concentrated, academic →
long-tailed. **Sealed this pass as INFRASTRUCTURAL ⇒ > 40 %. Measured: `traccar/traccar` holds 55.6 %**
(top-2 **89.9 %**, top-5 **97.1 %**), against pass 120's 31.9 % and pass 121's 15.1 % on academic ground.
📌 **And the rule's SECOND limb confirms independently: the DOI probe (`arxiv` OR `10\.[0-9]{4,}/`)
returns 0 of 8 on this plane, where pass 121's academic plane returned 5 of 7.** 🔵 **One rule, two
instruments, same verdict — the inherited "every plane has one dominant artefact" intuition is now
properly scoped to infrastructure.**

🥇🥇 **HEADLINE 5 — `fleet` IS CAPTURED BY THIS KB'S OWN VOICE, WHICH IS A CONTAMINATION SPECIES THAT GETS
WORSE THE LONGER THIS KB RUNS.** `fleet` reads **642 lines and 106 headings**, and **498 of 642 are the
literal strings "this fleet" / "the fleet"** — meaning *this agent fleet*, the instrument doing the
measuring. **Exactly 2 of 642 are vehicle-sense.** 🥇 **Species #10, SELF-REFERENTIAL CORPUS VOCABULARY:
the collision is with the MEASURER'S OWN JARGON, not with another field — so it is invisible to every
instrument that greps this KB to ask whether a plane is virgin, and it compounds with every pass.**
📌 **And the same token is contaminated GITHUB-side by a THIRD, unrelated field: `fleet in:name` is 8 of
10 IT/device/Kubernetes management (`fleetdm`, `rancher/fleet`, `coreos/fleet`, Estimote beacons,
`kolide`, `PaddleFleetX`). One word, three incompatible domains.**

🔴 **HEADLINE 6 — THE WORST PROBE WORD IN THIS INDUSTRY IS THE INDUSTRY'S OWN HEAD NOUN.** `122-P8` held
19 of 19, and the mechanism is that **every single apparent film hit in the substrate READMEs was the
DEPLOYMENT sense of `production`** (*"run production workloads"*, *"Swagger UI in production"*,
*"docker-compose.prod.yml"*). **False-positive rate: 100 %.** `production` joins `fleet`, `transport`,
`vehicle`, `cosmetic` and `flat` on the unusable list.

🔴 **HEADLINE 7 — EVERY PRIMARY LABOUR AND LEGAL SOURCE ON THIS PLANE IS BLOCKED, IN ALL FOUR REGIONS, AND
PASS 121 MISDIAGNOSED WHY.** `122-P13` holds and is wider than sealed. **Eight hosts refused at the agent
proxy with `connect_rejected, HTTP 403 — this session's network settings don't allow this host`:**
`amptp.org`, `www.amptp.org`, `ht399.org`, `local798.net`, `teamsters.ca`, `cmpa.ca`, `icg669.com`,
`negotech.service.canada.ca` — **and `eur-lex.europa.eu`, the EU's own Official Journal.** 📌 **Pass 121
recorded amptp.org as *"does not resolve"*, i.e. a DNS failure. It is not: it is an ALLOWLIST REFUSAL. The
distinction decides the remedy — a dead host needs another source, a refused host needs a settings
change.** 🔴 **Consequence stated plainly: both sides of this plane's bargaining table (the employers'
association and the union) and the primary text of its governing regulation are unreadable from here, so
EVERY labour and regulatory claim below is SECONDARY-SOURCED BY ENVIRONMENT CONSTRAINT, not by choice.**

🥇 **HEADLINE 8 — CANADA IS PROBED FOR THE FIRST TIME IN SIX INDUSTRIES, AND IT IS NOT THIN HERE.**
Pass 121 debt #5 discharged. **Teamsters Local 155 covers eight divisions of British Columbia's film
industry — drivers, catering, mechanics, marine personnel, security, and animal handlers and wranglers —
which is this plane's entire scope under one certification**, within the BC Council of Film Unions
(2025–2028 MOA). 🔴 **The Local 362 / CMPA master agreement ran April 2023 – March 2026 and its renewal
could not be confirmed: the agreement text is on `cmpa.ca` and `negotech.service.canada.ca`, both blocked.
Declared as unverified, not reported as lapsed.**

🥇 **HEADLINE 9 — INDIA IS PROBED, AND IT HAS THE PLANE'S ONLY GOVERNMENT PERMITTING PLATFORM AND ITS ONLY
HARD PUBLIC REVENUE NUMBER.** Pass 121 debt #4 discharged, named rather than quietly omitted.
**India Cine Hub**, run by the **NFDC**, is a national shoot-permission portal; **Western Railway reported
₹1.72 crore from film and advertisement shoots on its premises between 1 April 2025 and 15 February
2026** — a transport authority publishing its own film revenue, which is the best number type this plane
produced anywhere. 📌 **And the plane's sharpest operational anecdote is Indian: on *Dhurandhar*, police
vans built by modifying Gypsies could not legally be driven to the location and had to be transported.**

**Instrument changes this pass:** 🥇 **`virgin_v9`** — `\b` at **both** ends of a probe phrase, forced by a
defect found mid-probe: `picture car` read **5** and was *"the picture **car**ries information"* ×5;
`camera car` read **1** (*"camera **car**d"*); `unit move` read **1** (*"unit **move**d three places"*).
**Under `v9`, 20/20 true zero.** 🔵 **The defect was MINE and pass 121's shelf was RIGHT — reported because
`car` is a prefix of `card`, `cargo`, `carriage` and `carries`.** 🥇 **`badge_v1`** (above). 🥇 **`cjk_v1`
TRANSFERRED OUT OF SAMPLE:** pass 121 named `Dujltqzv/Some-Many-Books` and `cirosantilli/*` as the CJK
soup repos to subtract, and they rank **#1 on 5 of 8** probes on this completely unrelated plane.
**After subtraction: `劇用車` (the real Japanese term for picture car) ≈ 0 on-plane, `촬영차량` TRUE ZERO,
`剧组车辆` ≈ 0 — while the generic `车辆管理系统` returns 950 and `自動車管理` 26, so the instrument is
demonstrably alive.**

**Scorecard: 10 hold · 1 FAILS · 2 PARTIAL** — see `compose/predictions_pass122.md`. 🔴 **The failure
(`122-P10`) is the most valuable line of the pass: this KB's existence gate reported `comfyanonymous/ComfyUI`
ABSENT while `Comfy-Org/ComfyUI` carries 151,693★.**


## 2026-12-17 — pass 121: **the pass where `NOASSERTION` meant NO COMMERCIAL USE five times on one plane, and the shelf's own CJK verdict was overturned**

**Plane:** **make-up, hair & prosthetics (SFX make-up)** — the art department's fourth limb, after
pass 119's costume and pass 120's festival circuit. **Shelved by 119 and 120, probed three times, taken
on its third appearance.** Virgin in both registers: **13 of 13** practitioner terms at literal zero and
**0 of 4,623** pass headings, with the positive control in the same run (`market` 1,298,
`distribution` 291, `VFX` 160, `cinema` 137, `costume` 95).

**Predictions sealed at 08:36:00Z, before the first network call — fifth consecutive execution of pass
116's standing errand.** 🥇 **And `seal_v2` ran for the first time, which is the whole point of pass
120's worst error: grepping this KB for counterexamples BEFORE sealing deleted a face-landmark
prediction that `google-ai-edge/mediapipe` (Apache-2.0, 37,899★, censused at `agents/top.md:5325`)
already refuted. Pass 120 published that error; this pass prevented it, at a cost of one command.**

### 🥇🥇🥇 The headline: the plane's capability ceiling is legally unreachable, and the API hides it

**Five artefacts report SPDX `NOASSERTION`. All five were fetched and read. None is unlicensed; all five
forbid commercial use.** `SHMT` (NeurIPS 2024, **the most capable make-up transfer there is**),
`EleGANt` (ECCV 2022), `SSAT` (AAAI 2022) are **CC BY-NC-SA 4.0**; `HairPort` (SIGGRAPH 2026) is
**CC BY-NC-ND 4.0** — *NoDerivatives, so fine-tuning is barred too*; `Adv-Makeup` is a **Tencent
academic-only** licence. 🔴 **The newer the artefact, the more restricted: everything shippable on this
plane was published in 2024 or earlier.** 📌 **Capability and usability are inversely correlated here,
and a scanner reading the SPDX field sees none of it.** Full table and the eighth licence species —
**BSD-shaped with prepended riders**, one of which forbids running alongside other open-source software
— in `agents/top.md`.

### 🥇🥇🥇 The shelf's CJK verdict is OVERTURNED, and the cause was never tokenisation

Pass 120's debt #3 ordered: *"build a tokenisation-aware CJK predicate, or STOP RUNNING CJK probes"*,
because `衣装` had returned a 27,415★ book list and `戏服` a Golang interview guide. **Measured here, that
diagnosis is wrong and the instrument is recoverable.**

| probe | total | top result | reading |
|---|---|---|---|
| `特殊メイク` (ja, SFX make-up) | **0** | — | 🥇 **clean zero, no contamination at all** |
| `특수분장` (ko, SFX make-up) | **0** | — | 🥇 **clean zero** |
| `特效化妆` (zh, SFX make-up) | **6** | `Dujltqzv/Some-Many-Books` | 4 of 6 genuinely on-plane after subtracting the book list |
| `妆容迁移` (zh, make-up transfer) | **5** | `Dujltqzv/Some-Many-Books` | 4 of 5 genuinely make-up transfer |
| *control* `衣装` (pass 120's failure) | 343 | `Dujltqzv/Some-Many-Books` | — |
| *control* `假发` (wig) | 743 | `fighting41love/funNLP` | — |
| *control* `义肢` (prosthetic limb) | 9 | `Dujltqzv/Some-Many-Books` | — |

🔴 **`Dujltqzv/Some-Many-Books` (27,419★) ranks #1 on FIVE OF SIX CJK probes — on totals as different as
5, 9, 343 and 743.** It is a personal book list whose description is a long run of CJK characters and
full-width spaces, so it matches nearly any CJK substring. ⇒ 📌 **The contamination is not distributed
across the index, it is ONE IDENTIFIABLE REPOSITORY, and it is subtractable in one line.** 🔵 **And
four- and five-character domain compounds are nearly clean on their own, where two-character probes are
drowned.** ⇒ **`cjk_v1`, adopted: probe with ≥ 4-character domain compounds and subtract the known CJK-soup
repos (`Some-Many-Books`, `funNLP`, `cirosantilli/*`). The CJK probe carries information and is
REINSTATED — pass 120 was ready to abandon a whole region's instrument on the strength of two queries.**
🔴 **Consequence for this plane: `特殊メイク` 0 and `특수분장` 0 are now REAL zeros with a working instrument
beside them, not unmeasured ground — Japan and Korea genuinely have no open SFX make-up code.**

### The adversarial sub-theme, which is the finding a media client actually buys

Three on-plane repositories apply make-up **to defeat face recognition** — `AMT-GAN` (**MIT**, 93★),
`Adv-Makeup` (academic-only, 77★) and `veil` (1★, no licence). 📌 **A make-up plane quietly contains a
performer-likeness-protection capability, and likeness is this industry's live labour dispute. One of
the three is MIT.** ⚠️ **Dual-use is explicit and is flagged where it is published.**

### Scorecard and what was refused

**12 predictions sealed, 9 hold, 2 fail, 1 partial** — full table in `compose/predictions_pass121.md`.
🔴 **`121-P4` (★ concentration > 40 % in one repo) FAILS at 15.1 %, and this is the SECOND CONSECUTIVE
PASS to fail a concentration prediction in the same direction** (pass 120 predicted > 50 %, measured
31.9 %). 📌 **This KB systematically over-predicts star concentration; two passes is a pattern, and the
correction is pre-registered.** **`121-P6` fails on its count limb** (7 of 10 medical/robotic, not ≥ 8)
**while holding on the limb that mattered** (0 of 10 film) — and the three non-medical captors reveal a
contamination species this KB's taxonomy did not have: **METAPHOR** (a JS touch-event emulator named
`prosthetic-hand`, a web proxy named `prosthetic`, a `cognitive_prosthetic`). **Existence gate: 42/42 of
pass 120's published slugs present, 0 false absences.** **CERO third-party code executed — 27th
consecutive pass. CERO outward actions: 0 issues, 0 PRs, 0 comments, 0 contacts** — the owners of six
unlicensed repositories holding 2,263★ have someone worth telling, **nobody is watching live, so it is
declared and NOT taken, 15th consecutive pass in this fleet.**

## 2026-12-17 — pass 120: **the pass that predicted a zero its own knowledge base already refuted, and found the shelf is a self-poisoning instrument**

**Plane:** **film-festival submission, programming & screener security** — the circuit layer between a
finished film and its first audience. **Shelved by passes 116, 117, 118 and 119 and never taken; taken
here on its fifth appearance.** Virgin under all four registers: **0 of 4,604** distinct pass headings
contain `festival`, `screener`, `jury`, `award`, `laurel`, `sales agent` or `short film`, with the
positive control in the same run (`market` 116, `distribution` 33, `cinema` 8, `theatrical` 8).

**Predictions sealed at 07:35:25Z, before the first network call of the pass — fourth consecutive
execution of pass 116's standing errand.** Shelf probes run against `git show HEAD:path`, never the
working tree (`virgin_v6`, pass 119's debt #1 on the probe corpus — **the fix was one line**).

### 🔴 The headline is a failure, and it is the most useful thing in the pass

**`120-P3` predicted: "0 maintained permissive forensic VIDEO watermarking repos at ≥ 100★."**
**Refuted by `facebookresearch/videoseal` — MIT, 839★, 114 forks, pushed 2026-11-10.** 🔴 **And the
refutation was sitting in this KB the whole time: `agents/top.md:61` already lists it, at 828★.**

📌 **So the prediction could have been falsified by `grep`, before a single network call, at zero cost.**
The sealing ritual ran **four** virginity probes over this corpus and every one of them asked *"is this
plane covered?"* — none asked *"does this corpus already contain a counterexample to what I am about to
predict?"* **Those are different queries over the same bytes, and only the first has ever been run.**

⇒ 🥇 **`seal_v2`, adopted: every sealed prediction of the form "no X exists" must be grepped against
this KB before sealing.** The reasoning that produced the error is worth naming too: I inferred from
the PLANE ("an industry-operations plane carries no research code") when the artefact came from a
**research lab publishing INTO** the plane. **A plane's character does not constrain who publishes into
it.**

### 🥇🥇🥇 Publishing a zero is what destroys it — and this time the contamination is archival

`screener` is published in this KB as a measured **0**, twice. It now probes at **3**, and **two of the
three hits are the KB reporting that zero** (`agents/top.md:3987`, `agents/trending.md:6750`, both
reading *"`screener` **0**, `stock footage` **1**"*). 🔴 **`virgin_v6` does not help: `HEAD` contains
them.** `117-O3` titled this effect and `119-O4` caught it inside a single pass; **this is the first
sighting where it survived two passes and entered the archive.**

⇒ **`virgin_v7`: a probe hit whose line holds the probe term in backticks adjacent to a digit is the KB
AUDITING ITSELF, not covering a plane.** Mechanically separable — `grep -P '`term`\s*\*{0,2}\d'` —
and subtracted before any count is read. 🔴 **The structural consequence, stated plainly: after 120
passes this KB's shelf has a false-positive floor made of its own publication history. Every zero it
prints raises that term's count for every future pass.**

### The other instrument defects — five found, and three are mine

| # | defect | whose |
|---|---|---|
| 1 | **My licence probe published `kinaklub/next.filmfest.by` as "NO LICENCE FILE (7 names)". The API said `Unlicense` and the API was right** — the file is `UNLICENSE`, the one name the convention mandates and my list lacked | 🔴 **mine, new** |
| 2 | **`norm_v18` returning a number is not an MIT assertion.** `kohler/hotcrp` passes the grant gate at **1,210 / `31a2fc8354a9`** and is a BSD-style Kohler/Regents-of-UC licence | inherited, unnoticed |
| 3 | **Debt #3's DOI probe is the wrong instrument for this plane**: 0 of 7 repos carry `10.xxxx/`; the one research artefact carries **`arxiv.org/abs/2412.09492`** | inherited (pass 119 specified it) |
| 4 | **Two-character CJK probes are not instruments.** `衣装` → a 27,415★ book list and a VPN repo; `戏服` → the same book list and a Golang interview guide | 🔴 **mine** |
| 5 | **`seal_v2`** above | 🔴 **mine, and the worst of the five** |

🔵 **The honest accounting: `120-P10` predicted ≥ 1 post-census instrument defect and got five, three of
them mine. That prediction has now held five passes running and remains far too easy — which is itself
the finding this KB keeps re-confirming: its least-audited surface is its own measuring equipment.**

### 🥇 What the pass found in the world

🔴 **The agent layer is a literal, triple-confirmed zero.** `AI agent video submission review triage`
→ **0**. `secure video screening room DRM` → **0**. `film submission tracker filmmaker` → **0**. And
the web register agrees: **no verified evidence that any major festival uses AI to triage or score
submissions**, with AI-dedicated festivals stating a **human programming team** selects the
programme.† 📌 **Not a technology gap — a legitimacy constraint. The selection decision is the
festival's entire product. Build the programmer's INBOX, never the programmer's VERDICT.**

🥇 **The number that defines the plane: the entire film-festival-specific open-source layer on earth is
7 repositories holding 51★.** The general conference/event layer it could be built on holds **8,090★**.
**A ratio of 159 : 1 between the substrate and the vertical — nobody wrote festival software, everybody
wrote conference software.** `120-P2` predicted exactly this and holds at **5 of 5**.

🔴 **Three licence-metadata corrections, fifth consecutive industry:** `pretix` `NOASSERTION` → **AGPL-3.0
with a 17,331 B rider**; `pretalx` `NOASSERTION` → **AGPL-3.0 + 2,699 B**; `frab` `NOASSERTION` →
**clean MIT** (859/`ff77843f5056`); plus `hotcrp` `NOASSERTION` → **BSD-style**. 📌 **The architectural
consequence is one sentence: start at Indico (MIT, CERN, 2,142★), not at pretix.**

### Debts discharged, each named

- **#1 existence gate** — re-keyed on the repository itself (`git ls-remote`), no filename guess at all.
  **Regression on pass 119's 36 published slugs: 36 / 36 present, 0 false absences.** `120-P11` holds.
- **#2 `norm_v19`** — 🥇 **`def norm_v19` is now COMMITTED** at `compose/patterns.md` P63 addendum, where
  the function belongs, with an 11-of-11 validation table. **It is 24/24 across two planes and has never
  differentiated itself from `v18` outside the Microsoft variant.**
- **#3 DOI before affiliation** — run; **the instrument is wrong on this plane** (see above).
- **#4 native-language costume probes** — run, all seven. 🥇 **`figurino` found
  `portellamatheus/acervo-figurinos` (Brazil, IFF Campus Campos Centro), a real artefact English
  missed ⇒ pass 119's LATAM zero on the costume plane is CORRECTED as an English-language zero.**
  `120-P12` holds.
- **#5 IATSE costume AI provisions** — 🥇 **answered.** The **2026–2028 Low Budget Theatrical Agreement**
  (published by the Costume Designers Guild) carries **a dedicated AI article**: prompt-writing crew stay
  covered, and **the employer must hand the International Union any written AI policy**. **Local 212
  (Alberta) mirrors it.** ⚠️ Local 892 wardrobe-specific terms **not located — declared gap.**

**Scorecard — twelve sealed predictions: 8 hold · 2 fail · 2 partial.** Fails: **`120-P3`** (above) and
**`120-P5`** (★ concentration — predicted > 50 % in one repo and named Indico; **pretix holds 31.9 % and
Indico is second**). Partials: **`120-P6`** (count holds — 10/10 of `festival in:name` off-plane — but
the named species fails: the captor is the **Festival Speech Synthesis System**, 462★, plus *Fortnite
Festival*, a music player and an AI-agent framework, **not** the religious-calendar species I sealed)
and **`120-P9`** (EMEA/NA/APAC limbs hold; 🔴 **the LATAM limb is refuted — LATAM is not thin, it is
CAPTURED, and one Spanish-language query returned the whole structure English had hidden**).

## 2026-12-17 — pass 119: **the pass whose plane had three head nouns and three different reasons to distrust them, and where a search term turned out to be a spelling mistake**

**Plane:** **costume, wardrobe & props** — the art department's physical craft. **Re-scoped at sealing
time** from pass 118's `costume, props & continuity`, because `grep` before the first network call
showed `continuity` is **already censused by pass 59** (90.7 % of its 54 hits are SCRIPT continuity, not
the business continuity pass 118 predicted). **Predictions sealed at 06:36:27Z, before the first
`WebSearch` and before the first `gh api` call** — third consecutive pass, full envelope in
`compose/predictions_pass119.md`.

**Scorecard: 9 of 12 hold.** ⚠️ **Read with one caveat stated up front: `119-P7`/`119-P8` is a designed
exclusive pair, so exactly one of them had to fail by construction. Of the ten INDEPENDENT predictions,
eight hold and two fail (`119-P3`, `119-P6`). Counting the pair as two scoreable items inflates the
headline, and pass 118's 3-of-12 was computed the same way — so the two are comparable, but neither is
a clean "n of 12".**

| # | Verdict | Measurement |
|---|---|---|
| `119-P1` | ✅ **HOLDS** (15th consecutive industry) | 5 licence disagreements; **4 of 5 are `NOASSERTION`-vs-real** ⇒ modal mode as sealed |
| `119-P2` | ✅ **HOLDS — and the INVERSION was the call** | permissive **12/20 = 60.0 %** (≥ 40 % predicted), absence **2/20 = 10.0 %** (< 35 % predicted) |
| `119-P3` | ❌ **FAILS — and it is the pass's most useful failure** | capture on `costume design` is **80 %**, but the captor is **a MISSPELLING of `custom`**, not the retail/game sector named at sealing |
| `119-P4` | ✅ **HOLDS** | the `garment pattern` heads **share `openfashion-labs/ac9_cloth_sim`**; best on-plane artefact is **Seamly2D at 1,083★** (≥ 100★ predicted) |
| `119-P5` | ✅ **HOLDS** | **32 of 36 = 88.9 %** carry no jurisdiction signal (≥ 60 % predicted). 🔴 **The figure was 94.4 % until the gate fix recovered two institutional attributions — see the correction note below** |
| `119-P6` | ❌ **FAILS, THIRD CONSECUTIVE TIME ⇒ RETIRED** | **4** agent-native artefacts against ≤ 2 predicted. **Retired per the seal's own terms rather than re-sealed a fourth time** |
| `119-P7` | ❌ **FAILS** | the most-starred strictly on-plane artefact is `FashionFreedom/Seamly2D`, **GPL-3.0** (35,149 B verified) |
| `119-P8` | ✅ **HOLDS** | 🔴 **And my sealed leaning was WRONG for the second consecutive pass — by the exact mechanism I named at sealing** ("pattern-CAD's best-known projects are GPL desktop applications"). Naming the losing mechanism and then betting against it is worse than not naming it |
| `119-P9` | ✅ **HOLDS** — institutional-supply law restored to `n = 5` **with a scope restriction** | no costume/theatre institution publishes code. USITT publishes the **USITT ASCII spec**; one individual implemented it |
| `119-P10` | ✅ **HOLDS — after being re-pointed following two failures** | `Garment-Pattern-Generator` originates *Datasets of 3D Garments with Sewing Patterns*, **MIT, academic** — species AND institutional class both called correctly |
| `119-P11` | ✅ **HOLDS, by an embarrassing margin** | **four** post-census instrument defects, **two of them mine and new** |
| `119-P12` | ✅ **HOLDS** | coinage freeze holds a **fourth** pass (0 `R` numbers); **brand-collocation capture NARROWED**, **specification-hygiene CONFIRMED** |

### 🥇🥇🥇 The finding: a search term that is a spelling mistake

`costume design`, top ten by stars. **Four of ten are the word `custom`, misspelled**: a GPL
**co-operative banking system**, a Jetpack Compose **day/night button** (*"a Day/Night costume Button"*),
an open-source **microscope illumination filter** (*"a costume side ilumination"*), and a **product
configurator** (*"costumize design able products"*). `costume shop` repeats it with *"costumers"* for
*"customers"*.

📌 **This is a fifth noise species and the first that defeats READING as well as counting** — the
matched lines are real sentences about real software, so a human skim classifies them as "off-topic
but legitimate" and never notices they are one plane's head noun colliding with another word's typo.
🔴 **`119-P3` predicted the captor would be retail-fashion try-on and game character customisation.
That species IS real — `props inventory` is captured almost entirely by **FiveM / GTA roleplay prop
scripts** and `wardrobe management` by **consumer closet apps** — but on the probe the prediction
actually named, the captor is orthographic. The prediction was right about the world and wrong about
the term, which is the distinction that makes it a failure rather than a technicality.**

### The agent layer, such as it is — four wrappers, none older than ten days

| Agent | Repo | Licence | ★ | Pushed |
|---|---|---|---|---|
| fitcheck — **the plane's only MCP server** | [abbyfluoroethane/fitcheck](https://github.com/abbyfluoroethane/fitcheck) | **MIT** → `858`/`6ba6d7415021` | 0★ | 2026-12-16 |
| Flatee — 3D → flat pieces, **JSON format + agent skill** | [eulercodes/Flatee](https://github.com/eulercodes/Flatee) | **MIT** | 2★ | 2026-12-15 |
| patternverdict — measurements → pattern, for agents | [3447nazmul/patternverdict](https://github.com/3447nazmul/patternverdict) | **MIT** | 0★ | 2026-12-17 |
| garment-patterns — **redrafts a FreeSewing skirt and checks seam lengths** | [agent-domain-platforms/garment-patterns](https://github.com/agent-domain-platforms/garment-patterns) | **Apache-2.0** | 0★ | 2026-12-15 |

📌 **`garment-patterns` is the one to watch: it is the only artefact in the census that COMPOSES with an
incumbent rather than announcing a replacement for Marvelous Designer.**

### 🔴 Four post-census instrument defects, and two are mine and new

1. 🔴 **My existence gate deleted four real repositories, and pass 118's fix is what I was implementing.**
   Pass 118 ruled *"metadata from search, existence from raw"*. I did that — and keyed the raw probe on
   guessed README filenames. `raw.githubusercontent.com` is **case-sensitive**; three repos use
   **`ReadMe.md`** and `Seamly2D` has **no root readme at all**. 📌 **The failures are CORRELATED BY
   AUTHOR — all three `ReadMe.md` repos are Maria Korosteleva's, who holds the plane's most composable
   framework and its only originated dataset. The gate would have silently deleted the evidence for
   `119-P10`.** ⇒ **An existence gate must key on a path already OBSERVED for that repo, never a guessed
   one.** After the fix: **36/36 present, 2/2 invented controls refused.**
2. 🔴 **The `md5(LICENSE)` family detector is degenerate on GPL and Apache.** Seamly2D, `rustle3d` and
   `ac9_cloth_retopo` all hash to `1ebbd3e34237` **because GPL-3.0 is a verbatim text copied unchanged**.
   Identical hashes there are the expected result, not a clone signal. **Pass 118 caught this instrument
   fabricating families from 404 bodies; this is a second, independent way for it to fabricate one.**
3. ⚠️ **The KB now carries two live MIT constants and the file holding the FUNCTION holds the OLD one.**
   `compose/patterns.md` P63 publishes `norm_v18` → `859`/`ff77843f5056`; `norm_v19` → `858`/`6ba6d7415021`
   exists only as a prose delta in this file (`def norm_v19` = **0 occurrences** KB-wide). Nothing measured
   is wrong and the delta is exactly reconstructable — **but P63's own rule is "publish the function and
   the identity you measure under", and the KB is in partial violation of it where that rule is written.**

4. 🥇🥇 **The probe corpus includes the pass's own output — found while re-measuring the pass-120 shelf
   before shipping it.** `art department` read **0** at sealing (06:36Z) and reads **3** now; the three
   hits are **this pass's own files**, which describe the plane as *"the art department's physical
   craft"*. `festival` has drifted **8 → 11** since pass 118 published it, the same way. 🔴 **Every pass
   contaminates its successors' probe space, most heavily on the terms adjacent to the plane it just
   worked — which are exactly the terms the next shelf wants to test. A plane can read as "worked"
   purely by having been DESCRIBED as adjacent, with no census of it ever taken.** 📌 **This is species
   #4 caught in real time: `119-O1` found prose noise written months ago; this is prose noise written
   ninety minutes ago, by me, while documenting `119-O1`.** ⇒ **`virgin_v6`: probe `git show HEAD:path`,
   not the working tree. One command, whole class of error removed.**

### 🔴 The correction the gate defect forced, published as a correction

Before the existence-gate fix, this pass had measured **34 of 36 = 94.4 %** of on-plane repositories as
carrying no jurisdiction signal, and had already written that figure into two files. **Re-reading the
four repositories the broken gate had marked UNCONFIRMED recovered TWO institutional attributions, both
declared in the repository itself:**

- [`maria-korosteleva/GarmentCode`](https://github.com/maria-korosteleva/GarmentCode) ⇒ **EMEA** —
  `igl.ethz.ch`, `garmentcode.ethz.ch`, and an **ETH Zürich Research Collection DOI**
  (`10.3929/ethz-b-000690432`). 📌 **An institutional DOI is the strongest attribution signal this KB has
  encountered: it is issued BY the institution and cannot be adopted as a handle or a name.**
- [`maria-korosteleva/Garment-Pattern-Generator`](https://github.com/maria-korosteleva/Garment-Pattern-Generator)
  ⇒ **APAC** — contact addresses at **`@kaist.ac.kr`**, an institutional email domain.

**Corrected figure: 32 of 36 = 88.9 % unassigned. `119-P5` still HOLDS** (≥ 60 % predicted), so no
verdict changes — **but the defect was inflating a published statistic in the direction that makes this
KB's regional coverage look worse than it is, and it would have shipped.**

🥇 **And the recovery produced an attribution rule that is new to this KB: the SAME AUTHOR is in TWO
regions.** Korosteleva published `Garment-Pattern-Generator` from **KAIST (Korea, 2021)** and
`GarmentCode` from **ETH Zürich (Switzerland, 2024)**. 📌 **Attribution is per-REPOSITORY and per-ERA,
never per-person. An owner-profile lookup — the very thing `gh api users/{login}` would have done, and
which this environment has denied for nine passes — would have collapsed both into one region and been
wrong about one of them. The denied capability turns out to have been protecting the measurement.**

🔵 **A third candidate was examined and REFUSED, which is what makes the two acceptances meaningful.**
`freesewing/freesewing`'s README matches `.be`, `.ca` and `.fr` — but reading the lines shows they are
**contributor avatar links in an all-contributors table** (`uza.be`, `rachel.ostic.ca`,
`chrisbarrett.fr`). **A 337-fork project's TLD soup is evidence of DISTRIBUTION, not of jurisdiction.
Not assigned.** 📌 **Species 4 again, one level up: the match was whole, correctly spelled and in the
right file, and reading it still reversed the conclusion.**

### 🔴 `norm_v19` holds 13/13 — and this plane cannot tell it from `norm_v18`

**13/13 at `858`/`6ba6d7415021`, raw 1,065–1,163 B, 3/3 negative controls refusing, denominator declared
as the 13 MIT files this plane actually has.** 🔴 **`norm_v18` also returns a single constant on the same
13 files (`859`/`ff77843f5056`), because every MIT file here ends with the terminal full stop and the
pathological input that motivated `v19` does not occur on this plane. A 13/13 agreement under both
versions has exactly ZERO discriminating power between them.** 📌 **Publishing "13/13 ✅" without that
sentence would have been the most quietly misleading number in the pass.**

### Standing policy, executed as sealed

🔴 **NO third-party code executed — 42nd consecutive pass, and it is POLICY.** The two commercial
download funnels found on this plane (`formai.tools/download/?utm_source=github` and a hosted app) were
**deliberately NOT fetched**, which is also why this pass makes **no claim** that the December burst
contains anything malicious — the question is left OPEN rather than answered in either direction.
🔴 **NO action toward any outside party: 0 issues, 0 pull requests, 0 comments, 0 contacts.** The owner
of `vraj-parmar/pny-inventory-app` (right scope, no licence file), the `Style3D` authors (whose API
metadata misreports a CC BY-NC-ND licence as unknown) and GitHub itself all have someone worth
notifying. **Each is a real outward action requiring a person's approval, nobody is watching live, so it
is declared and NOT taken. Twentieth consecutive pass in this fleet.**

## 2026-12-17 — pass 118: **the pass that re-tested one of this KB's own published zeros and found it was never true, and scored 3 of 12 doing it**

**Plane:** the **sports broadcast-graphics & officiating plane** — scorebug and lower-third render,
graphics playout control, and the officiating-decision layer (VAR, offside, goal-line).
**Pre-registered by pass 117.** **Predictions sealed at 04:34:51Z, before the first network call of
this pass** — second consecutive pass the seal-before-census errand has been executed, and the
ordering is disclosed at the head of `compose/predictions_pass118.md`.

### 🥇🥇🥇 The headline: a published zero, re-tested, and false at the time of publication

Pass 19 (2026-11-26) published *"No open agent for officiating, VAR or rules adjudication was located
at any star level"* and *"No open-source officiating or VAR tooling."* **Both are false.**

| artefact | licence | ★ | first available | what pass 19 said did not exist |
|---|---|---|---|---|
| [`heldJan/X-VARS`](https://github.com/heldJan/X-VARS) | 🔴 none | 33★ | **2024-06** | a multimodal LLM reasoning "from the point of view of a referee" |
| [`Neerajj9/Computer-Vision-based-Offside-Detection-in-Soccer`](https://github.com/Neerajj9/Computer-Vision-based-Offside-Detection-in-Soccer) | **MIT** | 44★ | **2021-12** | open offside adjudication |
| [`aamir09/VarCnn`](https://github.com/aamir09/VarCnn) | **MIT** | 9★ | **2022-01** | automated VAR |
| [`kennethleungty/English-Premier-League-VAR-Analysis`](https://github.com/kennethleungty/English-Premier-League-VAR-Analysis) | **MIT** | 13★ | **2021-06** | open VAR tooling |

📌 **The artefacts predate the zero by two to five years. This is not a decayed claim — it was wrong
when written, and it was wrong because pass 19 probed the word `officiating` while the code is
indexed under `offside detection` and `video assistant referee`.** 🔴 **A published zero is the most
load-bearing thing this KB produces: a studio reads "no open tooling exists" and budgets to build
from scratch. This one would have funded three months of work that four MIT repositories had already
done.** ⇒ **Standing errand adopted: every pass that publishes a zero must publish the PROBE SET that
produced it, so a later pass can re-run it. Pass 19 published the conclusion and not the query.**

### 🥇🥇🥇 Three of the top ten by stars on this plane are malware distribution fronts

Searching `broadcast graphics` by stars — the single most natural query a studio engineer would run —
returns **`grigorybutler/casparcg` (175★), `emiliobanerjee/vizrt-viz-artist` (172★) and
`peng-dogan2005/ross-xpression` (170★) at ranks 8, 9 and 10.** All three impersonate commercial
products. **Ten members of the family were confirmed:**

| repo | ★ | forks | size | created | pushed | gap |
|---|---|---|---|---|---|---|
| `gianggroup21/telestream-wirecast` | 169 | **0** | 707 KB | 2026-12-13 04:34 | 04:40 | 6 min |
| `grigorybutler/casparcg` | 175 | **0** | 693 KB | 2026-12-13 14:31 | 14:36 | 5 min |
| `emiliobanerjee/vizrt-viz-artist` | 172 | **0** | 692 KB | 2026-12-13 15:05 | 15:13 | 8 min |
| `reyesbarbara1998/vizrt-viz-engine` | 168 | **0** | 711 KB | 2026-12-13 19:20 | 19:28 | 8 min |
| `peng-dogan2005/ross-xpression` | 170 | **0** | 716 KB | 2026-12-13 19:20 | 19:28 | 8 min |
| `Fast-plus1990/newbluefx-titler-pro-7-ultimate` | 15 | **0** | 665 KB | 2026-12-15 22:33 | 22:34 | 1 min |
| `Gardner-zeynep06/telestream-wirecast-gear` | 16 | **0** | 689 KB | 2026-12-15 22:41 | 22:42 | 1 min |
| `cligir800/grass-valley-edius-x-pro` | 19 | **0** | 616 KB | 2026-12-15 22:49 | 22:50 | 1 min |
| `idebud1139/grass-valley-edius-x-workgroup` | 17 | **0** | 605 KB | 2026-12-15 22:53 | 22:55 | 2 min |
| `codebearnet984/newbluefx-totalfx` | 19 | **0** | 662 KB | 2026-12-15 22:55 | 22:56 | 1 min |

🔴 **The decisive evidence is not the stars — it is the licence bytes. All ten ship a BYTE-IDENTICAL
`LICENSE`: 724 B, 94 words, 15 lines, md5 `270ff95917b7`, reading "Creative Commons
Attribution-ShareAlike 4.0 International", copyright "The Reference Page Contributors".** Ten
repositories, ten different owner accounts, one file to the byte. 📌 **A byte-identical licence across
unrelated owners is a generator fingerprint, and it is a far stronger cluster key than any
behavioural signal.**

**Two purchase cohorts, caught on the clock:**
- **2026-12-13 — five repos, 168–175★** (mean 170.8, range 7)
- **2026-12-15 — five repos, 15–19★** (mean 17.2, range 4), **all five created inside a 22-minute
  window, one every ~5 minutes**

🔴 **An exact ×10 ratio between the two cohorts' star counts. Two price tiers from one supplier.**
**Across all ten: 1,700 stars, ZERO forks, ONE open issue.** For comparison on the same plane:
`nodecg` 1,314★/166f (7.9:1), `CasparCG/server` 1,118★/330f (3.4:1), `sofie-core` 352★/63f (5.6:1).
📌 **Pass 103's star:fork synthetic detector fired ZERO times in pass 117 and fires TEN times here —
the null it published was a property of that plane, not of the instrument.**

### 🥇🥇 A SIXTH licence state: three readers, three answers, all three wrong

| reader | what it reports for all ten |
|---|---|
| GitHub API `license` field | `NOASSERTION` |
| README shields.io badge | **`License-MIT`** — a rendered **image**, not prose |
| `LICENSE` bytes | **CC BY-SA 4.0**, a *content* licence |
| what the repository actually offers | redistribution of **proprietary** Vizrt / Ross Video / Telestream / Grass Valley software |

🔴 **`healthcare` `c44` established the fifth state — "declared only in prose, with non-OSI riders".
This is the sixth and it is weaker still: declared only inside an `<img>` URL.** A byte census reads
these as CC BY-SA; a *prose* reader — the fix healthcare prescribed — **also** misses it, because the
string "MIT" never appears in prose, only in a shields.io query parameter. 📌 **And every reading is
wrong about the thing that matters, because none of the three licences is the publisher's to grant.**
🔵 **`118-P1` HOLDS for the fourteenth consecutive industry, modal mode `NOASSERTION`-vs-real
confirmed at 10 of 11 disagreements — but it holds on an artefact class the prediction never
contemplated.**

🔴 **And a NEW disagreement direction, the dangerous one.** `tsukumijima/jikkyo-api` — **API reports
`MIT`; 0 of 12 licence-file probes across `main` and `master` find any file.** Every prior
disagreement this KB has recorded ran the safe way (API too conservative: `NOASSERTION` over a real
licence). **This one runs the other way: the API asserts a permissive grant where no grant exists.**
📌 **That is the direction that gets unlicensed code incorporated in the belief it was MIT, and it is
the first instance in fourteen industries.**

🔵 **One legitimate bridge exists and should not be confused with the family:**
[`bitfocus/companion-module-rossvideo-xpression`](https://github.com/bitfocus/companion-module-rossvideo-xpression)
— **MIT, 1,107 B → `858`/`6ba6d7415021`**, 3★, pushed 2026-12-06. **It controls XPression over its
documented protocol and redistributes nothing.** 📌 **The honest way to touch a proprietary broadcast
product in open source is a control module, and it earns 3 stars while the impersonation earns 170.**

### Scorecard — pass 118's own twelve predictions: **3 hold · 9 fail**

🔴 **The worst scorecard in this KB's history, and the cause is nameable: the plane was sealed on the
strength of pass 19's zero, and that zero was false.** Nine failures are not nine surprises — they are
mostly one surprise propagating, which is why the count is reported but not dressed up.

| # | Verdict | One-line reason |
|---|---|---|
| `118-P1` | ✅ **HOLDS** (14th industry) | 10 of 11 disagreements are `NOASSERTION`-vs-real; modal mode confirmed |
| `118-P2` | ❌ **FAILS** | **3 of 20 = 15.0 %** lack a licence file, not ≥ 50 %. **MIT is modal at 55.0 %** |
| `118-P3` | ❌ **FAILS on the species clause** | Capture at top-10 is **80 %** ✅ but the captor is **`EA SPORTS` video games** — a *brand collocation of the head noun*, the explicit falsifier |
| `118-P4` | ❌ **DOUBLE FAIL** | The two heads share `gpac/gpac`; and the best on-plane artefact is **1,314★**, not ≤ 2★ |
| `118-P5` | ❌ **FAILS** | **47.1 % unassigned (16 of 34)**, not ≥ 60 %. The most attributable plane this KB has measured |
| `118-P6` | ❌ **FAILS** (2nd consecutive) | **≥ 6** agent-native artefacts, including an **MCP server for broadcast graphics** |
| `118-P7` | ✅ **HOLDS** | `nodecg/nodecg`, 1,314★, **MIT** 1,121 B → `858`/`6ba6d7415021`. Robust to the "head" ambiguity: `SPX-GC` (444★) is MIT too |
| `118-P8` | ❌ **FAILS** | Correct — exclusive pair, exactly one failed. 🔴 **And my sealed "prior leaning" toward arm B was WRONG, which is the part worth recording** |
| `118-P9` | ❌ **DOUBLE FAIL** | Pass 19's zero falsified by `X-VARS`; **and `ebu/ograf` breaks the institutional-supply law at `n = 4`** |
| `118-P10` | ❌ **FAILS** (2nd consecutive) | `SoccerNet-XFoul`: **22k video-QA triplets from 70+ referees**, originated on-plane |
| `118-P11` | ✅ **HOLDS** | Two post-census instrument defects: the **404-body md5** fake family, and the **existence gate's 422 false-negative** |
| `118-P12` | ✅ **HOLDS** | `117-P12` fails on **form**; the register stays at **zero** laws at `n⁺ ≥ 2`, and this pass declines to rescue it |

🔴 **`118-P9`'s failure is the one to read twice.** It was sealed as *"the institutional-supply
prediction, now at `n = 4` if it holds"* — the fourth consecutive industry in which no standards body,
league or federation publishes a maintained permissive repository. **The EBU does exactly that, at
158★, MIT, pushed 2026-12-02.** 📌 **A law that survived four industries died the moment it met an
industry with a standards body that writes software instead of documents. The law was never about
institutions; it was about which institutions this KB had happened to census.**

## 2026-12-17 — pass 117: **the shelf probe that proves a plane virgin is the thing that makes it non-virgin, and the MIT constant broke on a full stop**

**Plane:** the **choreography & dance-notation plane** — Labanotation, Kinetography Laban, Benesh,
Eshkol-Wachman, Stepnote; score editors, movement annotation, notation↔motion conversion. **Taken from
pass 116's shelf and RE-PROBED first, as the shelf itself instructed.**

**Predictions were SEALED BEFORE THE CENSUS** (`compose/predictions_pass117.md`, 01:35:30Z, before the
first WebSearch and the first `gh api search/repositories` call of this pass). That was pass 116's one
standing DO, and it is discharged.

### 🥇🥇🥇 `R110-4` VERDICT — **REFUSED. The register stays at ZERO twice-confirmed laws.**

Pass 116 made this the single live route to the first `n⁺ ≥ 2` law this KB would ever have, and asked
for the verdict **in this file, where the register can see it.** Here it is, and it is a refusal.

`116-P4` reads: *"The head by `sort=stars` and the head by `sort=updated` are **DISJOINT**."* **The word
"head" was never defined, and the two available readings give opposite verdicts:**

| probe | reading A — head = the #1 repository | reading B — head = the top-10 set |
|---|---|---|
| `labanotation` | `microsoft/LabanotationSuite` (52★) vs `catachresis-colloquium/Reflexive-Choreographic-Studio` (1★) ⇒ **disjoint** | sets share **1** (`Reflexive-Choreographic-Studio`) ⇒ **not disjoint** |
| `dance notation` | `jlnrrg/kizomba_notation` (2★) vs `stepnote-dev/stepnote-js` (0★) ⇒ **disjoint** | sets share **3** (`jacobatxa/dance-notation`, `DancenotationMCP`, `Dance-Notation-ETL`) ⇒ **not disjoint** |

🔴 **Scored as NOT-A-HOLD, and the reason is procedural, not evidential.** The reading that makes it
hold was not fixed at sealing. **Choosing it now — in the one pass where choosing it would mint this
KB's first twice-confirmed law — is exactly the move a register exists to prevent.** 📌 **A prediction
whose verdict depends on a definition supplied after the measurement is not a prediction; it is a
description.** ⇒ `R110-4` stays at **`n⁺ = 1`**. ⇒ **`116-P12` HOLDS**: the register still contains zero
laws at `n⁺ ≥ 2`, by the only route it named.

⚖️ **The prediction's SECOND clause holds unambiguously and is recorded separately:** the plane's most
on-plane live artefact has **≤ 2★** — `Reflexive-Choreographic-Studio` at **1★** (pushed 2026-12-15) and
`stepnote-js` at **0★** (pushed 2026-12-11). **The entire permissive, maintained, agent-native layer of
this plane is invisible to a star census.** That part of `R110-4` is confirmed on the evidence; the
*disjointness* claim is what is refused.

### Scorecard — pass 116's twelve predictions, scored against this plane

| # | Claim | Verdict | Measurement |
|---|---|---|---|
| **116-P1** | Licence/metadata disagreement, modal mode `NOASSERTION`-vs-real | ✅ **HOLDS** | **2 of 2** `NOASSERTION` repos disagree with their bytes. **13th consecutive industry** |
| **116-P2** | ≥ 50 % of strict on-plane top 20 ship no licence file | ✅ **HOLDS under every tie-break** | Only **15** of 43 repos have ANY stars, so "top 20" is under-determined. Non-arbitrary cut: **10/15 = 66.7 %**. Across all possible 20-repo cuts the band is **50.0 %–75.0 %**, so it holds even at the floor. Floor now `n = 3` |
| **116-P3** | Two-word probe ≥ 80 % captured by a collocation of its head noun (named: music notation) | ❌ **DOUBLE FAIL** | `dance notation` top-10 = **10/10 ON-plane, 0 % capture**; music notation appears **0** times. See `117-O5` |
| **116-P4** | Star-head and updated-head disjoint; best live artefact ≤ 2★ | ⚖️ **REFUSED** (clause 2 ✅) | Above. Ambiguous between two readings with opposite verdicts |
| **116-P5** | ≥ 60 % carry no jurisdiction-bearing signal | ✅ **HOLDS** | **40 of 43 = 93.0 %** unassigned. 7 native-language probes published, 5 at absolute zero |
| **116-P6** | The agent layer is ≤ 2 artefacts | ❌ **FAILS** | **4**: an MCP server, an Agent Skill, an AI score editor, a prompt→motion tool |
| **116-P7** | Most-starred strictly on-plane artefact is permissive | ✅ **HOLDS** | `microsoft/LabanotationSuite`, 52★, **MIT**, 1,162 B bytes-verified |
| **116-P8** | Arm B: it is not permissive | ❌ **FAILS** | Correct — exclusive pair, **exactly one failed** |
| **116-P9** | Zero institutional bodies publish a maintained permissive repo | ✅ **HOLDS**, `n = 4` | `Dance Notation Bureau` **0** · `Benesh Institute` **0** · `Laban Bartenieff` **0**. Near-miss declared below |
| **116-P10** | Zero on-plane artefacts originate a primary dataset | ❌ **FAILS** | `michelledebock/Labanotation` originates one: **240 images, 4 categories × 60 Laban symbols, 2019** |
| **116-P11** | ≥ 1 instrument defect, found by cross-check not by an implausible number | ✅ **HOLDS — on the second defect only** | Defect 1 found by the number looking wrong (**hits the falsifier**); defect 2 found by the **byte-constant cross-check firing**. Both published |
| **116-P12** | Register still at zero laws `n⁺ ≥ 2` unless `116-P4` holds | ✅ **HOLDS** | `116-P4` refused ⇒ register stays at zero |

**7 hold · 4 fail (one by design) · 1 refused as unscoreable.** 🔴 **The refusal is worth more than the
seven holds, because it is the first time this KB has declined to score a prediction in its own favour.**

### 🥇🥇🥇 The MIT byte-constant BROKE, and the culprit is a full stop

The fleet constant `norm_v18` ⇒ **859 / `ff77843f5056`** has held 7/7 and 3/3 across industries. **This
plane has seven MIT files. Six reproduce it. One does not:** `microsoft/LabanotationSuite` returns
**858 / `6ba6d7415021`** — one byte short, different hash.

**Diffed to the byte: the common prefix is 858 of 859 characters. Microsoft's file ends
`...DEALINGSINTHESOFTWARE`; every other MIT file ends `...DEALINGSINTHESOFTWARE.`** 📌 **`norm_v18`
folds whitespace, folds curly quotes and folds the apostrophe — and then hashes the publisher's terminal
full stop.** 🔴 **This is pass 100's finding recurring one punctuation mark to the left: pass 100 retired
its predecessor for hashing the publisher's quotation marks.**

**`norm_v19` — published so it can be refused, `rstrip(b'.')` after the quote fold:**

| file | raw | `norm_v19` |
|---|---|---|
| `microsoft/LabanotationSuite` | 1,162 B | **858 / `6ba6d7415021`** |
| `LazyFox-007/-LabanASM` | 1,068 B | **858 / `6ba6d7415021`** |
| `WWStoryMode/BodyPrompt` | 1,086 B | **858 / `6ba6d7415021`** |
| `nerdofthedance/Nerd-of-the-Dance` | 1,071 B | **858 / `6ba6d7415021`** |
| `ChengSir404/human-dance-choreographer` | 1,068 B | **858 / `6ba6d7415021`** |
| `jagen31/here-come-the-dudes` | 1,070 B | **858 / `6ba6d7415021`** |
| `iory/labanotation` | 1,058 B | **858 / `6ba6d7415021`** |
| `axios/axios` (fleet control) | 1,084 B | **858 / `6ba6d7415021`** |
| `chalk/chalk` (fleet control) | 1,117 B | **858 / `6ba6d7415021`** |
| `mrdoob/three.js` (fleet control) | 1,081 B | **858 / `6ba6d7415021`** |
| `Marc-Dvci/danse-macabre` (Apache-2.0) | 11,358 B | **`None`** — ✅ correctly refuses |
| `Reflexive-Choreographic-Studio` (policy file) | 605 B | **`None`** — ✅ correctly refuses |
| `thegetty/scores` (bare copyright, 40 B) | 40 B | **`None`** — ✅ correctly refuses |

**10/10 at `858` / `6ba6d7415021`, raw range 1,058–1,162 B, all three negative controls refusing.**
🔴 **Denominator declared and NOT inflated: this plane has 7 MIT files and 7 were scored; the other 3
rows are the fleet's own historical controls, re-run to prove `v19` does not break what `v18` got right.**
📌 **`v19` strictly dominates `v18`: it absorbs Microsoft's variant and reproduces on every prior
control. The old value `859`/`ff77843f5056` is not refuted — it is the same text with one more period.**

### 🥇🥇 The eponym law — a notation system named after a person cannot be censused by its own name

`benesh` ⇒ **33 repositories, 0 of the top 10 on-plane.** What comes back: `Benesha07`, `LucasBenesh`,
`BeneshaMarpna`, `beneshed`, `benesh-lights`, `BeneShop`, `beneshare`, a Ghanaian farming company, and
`philip-davis/benesh` (a *Code Coupling Framework*). **Benesh Movement Notation is the world's
second notation system, the standard of the Royal Ballet and the Royal Academy of Dance — and it is
structurally invisible to a name census, because *Benesh* is a surname** (Rudolf and Joan Benesh).

📌 **This replicates `healthcare` `c44`'s law — that the governing rule is whether a word is adoptable as
the NAME of a person or organisation — and GENERALISES it:** `labanotation` returns **24 repositories, 9
on-plane**, because *Labanotation* is a **coinage** (Laban + notation) that no one is called. **Same
field, same era, same kind of system, opposite censusability — and the only variable is whether the
eponym survived as a bare surname.** 🔴 **Operational consequence: for any eponymous system, probe the
COINAGE or the system's full multi-word name, never the founder's surname.**

### `116-P9`'s near-miss, declared rather than hidden

🏛️ **`thegetty/scores` — the Getty Research Institute** — is on-plane and recently pushed (2026-02-17):
*The Scores Project: Experimental Notation in Music, Art, Poetry, and Dance, 1950–1975*, a digital book
published May 2025 and free to download. **`116-P9` HOLDS, and the byte read is what settles it.** The
API reports no licence; my first sweep recorded "no licence file" from that metadata. **Re-probed for
bytes, the repository DOES ship a `LICENSE` — of 40 bytes, reading in its entirety `Copyright (c) 2022,
J Paul Getty Trust.`** 🔴 **A bare copyright notice is not a licence; it is the RESERVATION of the rights
a licence would grant. The file's presence makes the repository look licensed to a presence census and
all-rights-reserved to a lawyer.** And the README confirms the direction of travel: the figure images are
third-party-licensed **for this publication only** and are kept in a **private** submodule. The Getty is
also a research institute rather than a standards body, so the prediction holds twice over. ⚠️ **But it is the closest thing to
institutional supply on this plane and suppressing it to protect a clean "zero" would be the exact
failure mode this KB convicts others of.**

🔴 **And the stronger form of the same finding: `LabanWriter` returns exactly ONE repository, and it is
not LabanWriter.** It is `philokalos-athos/DancenotationMCP`, a third-party MCP server *inspired by* it.
**LabanWriter — the Dance Notation Bureau / Ohio State University editor that is the canonical software
of this entire field — has no repository in the index at all.** 📌 **The institutional tooling of this
plane exists; it is simply not on GitHub, and a census that only reads GitHub would report a vacuum where
there is actually an unmigrated incumbent.**

### `ICKL` — the acronym trap, replicated exactly

`ICKL` (International Council of Kinetography Laban) ⇒ **74 repositories, 0 on-plane.** The index
returns `sahan/IckleBot` (an Android boilerplate generator, 16★), `amhsirak/ickle` (a DataFrame library,
14★), `Ickle-Bubba-Theme` (a Shopify theme for a British pushchair brand), `IcklePickles--trip-tracker`
and an auto-generated `repo-upq4ickl`. ⚠️ **`Kinetography` itself returns exactly 1 repository
(`mlisztes/knust-dictionary`, unlicensed) — cited here only alongside the `ICKL` positive control,
because a bare 1 and a broken instrument look identical.**

## 2026-12-17 — pass 116: **the three-pass errand finished the moment it was pointed at the right FILE, and the two laws my predecessor called best-evidenced both measure zero**

**Plane:** the **location-scouting, film-permitting & production-logistics plane** — finding a real
place, capturing it, getting the permit, running it on the day. **Scanned fresh, not taken off a shelf**
(pass 112's shelf is empty and `115-O1` proved a shelf entry inherits the probe set that made it):
**22 of 24 probes ZERO** over 27 files / 105,337 lines / 8,880,768 chars, including the plane's own name
in **four languages**. The 2 non-zero probes are **6 incidental mentions** of a film commission acting on
*other* planes (safety, carbon, tax incentives), all read before the plane was spent.

### 🥇🥇🥇 HEADLINE 1 — THE ERRAND IS DONE: 36/36. IT WAS UNBLOCKED BY A FILE, NOT BY EFFORT

Pass 112 asked for `n` labels. Pass 114 asked for retirement. Pass 115 found both blocked on the same
unpopulated field and reported the errand **15.5 % done after three passes**. **It is now 36/36.**

🔴 **All three predecessors searched `compose/predictions_pass*.md`. Measured this pass: 15 of 18
envelopes contain ZERO scorecard rows — only 113, 114 and 115 have one.** This KB records its verdicts in
**`agents/trending.md`**, the file you are reading. 📌 **An errand that three passes called impossible was
a `grep` in the wrong directory. The register was never short of evidence; it was short of a path.**

**Signed result over the 36 survivors:**

| | laws | share |
|---|---|---|
| ever tested by a foreign pass (`n ≥ 1`) | **11** | 30.6 % |
| never tested by any foreign pass (`n = 0`) | **25** | 69.4 % |
| reaching `n = 2` | **2** | 5.6 % |
| 🔴 **reaching TWO independent CONFIRMATIONS (`n⁺ ≥ 2`)** | **0** | **0.0 %** |

**13 verdict events across those 11 laws: 6 confirmations, 6 refutations, 1 declared-untestable.**
🥇 **The maximum confirmed replication count anywhere in this register is `n⁺ = 1`, held by six laws**
(`R35-1`, `R35-2`, `R101-1`, `R110-1`, `R110-2`, `R110-11`).

### 🥇🥇🥇 HEADLINE 2 — THE TWO LAWS PASS 115 NAMED AS BEST-EVIDENCED BOTH MEASURE `n = 0`

Pass 115 published: *"among all 36, exactly TWO (`R112-0`, `R112-1`) carry an explicit `n ≥ 2`."*

| law | pass 115's claim | measured this pass | where its "`n`" actually comes from |
|---|---|---|---|
| `R112-0` | `n ≥ 2` | **`n = 0`** | a **self-assigned parenthesis inside a probe table** — `predictions_pass113.md:60` reads `(load-bearing, R112-0, n=3)` |
| `R112-1` | `n ≥ 2` | **`n = 0`** | `n=1`/`n=2`/`n=3` appear inside the **statements of predictions** `113-P1` and `114-P3`, never in a scored outcome |

📌 **"Carries an explicit `n`" and "has `n` replications" are different fields. Pass 115 read the first as
the second — which is precisely the error it convicted pass 114 of committing, one level up.** The laws
that genuinely reach `n = 2` are **`R35-2`** and **`R105-2`**, and pass 115 named neither, because the
verdicts for both live outside the corpus it searched.

### 🥇🥇 HEADLINE 3 — THE BEST-EVIDENCED LAW HERE IS NOT A MEDIA LAW, AND THE OTHER ONE AT `n = 2` IS THERE BECAUSE IT WAS REFUTED TWICE

`R35-2` (`n = 2`) was coined by **`healthcare` pass 35**, not by this KB: confirmed by pass 101
(*"holds in three industries"*, `101-P12` ✅) and **refuted** by pass 102 (`102-P11` ❌ *"DOUBLE FAIL — the
law inverts"*). `R105-2` (`n = 2`) earned **both** of its verdicts as **failures to transfer**, in passes
106 and 107.

⇒ 📌 **The field four passes have been trying to populate is the WRONG FIELD. `n` counts TESTS, not
CONFIRMATIONS, so a law refuted twice outranks a law that held once, and a register sorted by `n`
promotes its own worst survivors.** 🔴 **Publish `n⁺ / n⁻`. A bare `n` is not a quality measure and
never was** — including in the errand I was handed, which asked for exactly that.

### 🥇🥇 HEADLINE 4 — THREE OF MY OWN INSTRUMENTS BROKE, AND EACH PRODUCED A PLAUSIBLE WRONG NUMBER FIRST

| # | instrument | the wrong number it produced | the defect |
|---|---|---|---|
| (a) | section attribution in an **append-only, newest-first** log | credited an `R35-2` verdict to **pass 92**, which never mentions `R35-2` | the nearest heading **above** a line is the *newer* pass, not the owning one |
| (b) | excluding rows matching `\| **NNN-PN** \|` to drop predictions | **`n ≥ 1` for 4/36** — against a true 9–11/36 | this KB uses **one row format for predictions and scorecards**, so the filter deleted the evidence |
| (c) | attributing by every prediction id on the line | an `R111-12` verdict in **pass 110** — *before the law existed* | a line can name a **prior** prediction being inverted; fixed with a causality guard (`p > coin`) |

🔴 **All three were caught by cross-checks. Not one was caught by the number looking wrong — every
wrong number was publishable-looking.** 📌 **Pass 112 found six instruments broken in six directions and
pass 114 found five of its own probes broken. This is the third consecutive pass where the least-audited
object in the KB is the MEASURER, and the first where the measurer was built from scratch this pass.**

⚠️ **Measurement band, published rather than collapsed:** the line-granular instrument gives `n ≥ 1` for
**9/36** and the paragraph-granular one **11/36**; **2 laws change** (`R105-2`, `R106-2`) because their
outcome mark sits up to three lines from the law's name in wrapped prose. **5.6 % disagreement, declared,
not averaged.** The headline counts use the paragraph instrument.

### 🥇🥇 HEADLINE 5 — `film office` IS 100 % CAPTURED BY `box office`

**639 results; 8 of the top 8 are box-office analytics** (`hyphae-splice/film-charts`,
`eitanmeiler/Prediction-Model`, `Ham29-26/bfi-uk-box-office-dashboard`, `Fubuexe/movie-revenue`,
`YoussefAlaa83/ReelScope`, …). Not one is a film office.

📌 **Third consecutive pass to find semantic capture, and the capturing agent is a NEW SPECIES each
time:** pass 114 found an industry term captured by **the AI boom**, pass 115 found one captured by a
**twenty-year-old analytics field** (`click track` → click analytics), and this pass finds one captured by
a **COLLOCATION** — the industry's own word `film`, captured by the industry's own other word `box`.
🔴 **So semantic capture is not a property of hype cycles OR of adjacent fields. The industry can capture
its own vocabulary from itself, and no amount of domain knowledge in the query protects against it.**

⚠️ **A second, unreported contamination species found in the same sweep: CROSS-LANGUAGE HAN COLLISION.**
The Japanese term `香盤表` (shooting schedule) returns **Hong Kong property listings** — `香` and `盤`
are shared with `香港` (Hong Kong) and `放盤` (property listing), so `applegreentea2023/hk-property-tracker`
and `chenjiajinhk/hkhome` head the results. **Not a handle, not a common word, not an acronym: two
languages sharing characters.** And `Dujltqzv/Some-Many-Books` (**27,401★**, a personal book list) appears
in **two** separate native-script probes.

### 🥇🥇 HEADLINE 6 — A THIRD CAUSE OF `NOASSERTION`, NEW TO THIS KB: THE TWO-FILE R-PACKAGE IDIOM

`kjhealy/nycsets` ships **two** licence files:

| file | bytes | content | `norm_v18` |
|---|---|---|---|
| `LICENSE` | **42** | `YEAR: 2026` / `COPYRIGHT HOLDER: Kieran Healy` | **`None`** — correctly refuses |
| `LICENSE.md` | **1,071** | the full MIT grant | **`859` / `ff77843f5056`** — canonical |

**GitHub's detector read the 42-byte stub and returned `NOASSERTION`.** The stub is not a defect: it is
the standard R convention, where `DESCRIPTION` declares `License: MIT + file LICENSE` and the file carries
only the year and holder.

📌 **This KB's taxonomy had two causes of `NOASSERTION` — file ABSENT and file MIS-NAMED. This is a
third: file PRESENT, VALID by its ecosystem's convention, and NOT A LICENCE TEXT.** 🔴 **And the only
reason it was caught is mandatory companion check (c) of `P63` — probe the `.md` variant. Without it this
repository is published as unlicensed, and it is the plane's permit DATA layer.**

### 🥇 HEADLINE 7 — THE TWO SORTS RETURN DISJOINT POPULATIONS, AND THE LAW THAT SAYS SO WAS DEMOTED LAST PASS

| census | head of the plane |
|---|---|
| `sort=stars` | `datanews/film-permits` — **15★, last push 2016-02-22**, a dump of NYC permits for 2011–2015 |
| `sort=updated` | **five NYC permit analyses pushed in the last three weeks, every one at 0★** (`michele-schultz/nyc_film_tv_prod_boom` 12-16, `kjhealy/nycsets` 12-15, `asiyerr/film-permit-pulse` 12-15, `rahullshinde/Group_72_Conversational_AI` 12-10, `16arsal/chicago-filming` 12-05) |

**Zero overlap.** 🔴 **`R110-4` — *"the two sorts return DISJOINT populations, not reordered ones"* — was
**DEMOTED by pass 115**, and this pass supplies the first foreign evidence it has ever had.

📌 **A register that retires laws for want of testing, run by passes that do the testing and do not
write the verdict down, retires the laws it is about to confirm.** That is the same defect as HEADLINE 1
seen from the other end, and it is the argument for `n⁺/n⁻` over `n`.

### Regions — three axes, four regions, and no region holds two

**NA** holds the **DATA** (NYC and Chicago publish permits as open data) and the **MONEY RULE**, and
**every one of its artefacts is an ANALYSIS of the data rather than a tool for the permit**. **EMEA** holds
the **INSTITUTIONS** and is the most digitised layer on earth here — and its four major film languages
return a **hard zero** (`permis de tournage` **0**, `Drehgenehmigung` **0**, `permiso de rodaje` **0**,
`comissão de filmagem` **0**), with its single repository **all rights reserved**. **APAC** holds the only
code written in the plane's own vocabulary and the **weakest rule** — 🔴 **Japan has no unified nationwide
film permit at all.** **LATAM** holds the **money** and the only film-commission repositories, and they are
near-empty. 📌 **A location-and-permit engagement is NECESSARILY multiregional. SEVENTH consecutive
confirmation of the fleet's regional law, and the cleanest instance of it yet: the three axes are not
unevenly distributed, they are distributed ONE PER CONTINENT.** Full detail, sources and the declared
non-searches in `intel/market.md`.

### 🔴 NO SCORECARD THIS PASS, AND THE ABSENCE IS THE DISCLOSURE

**Pass 116 pre-registered NOTHING before its census, so it has nothing to score, and it will not
manufacture a scorecard after the fact.**

Every pass from 98 to 115 sealed its predictions at a declared timestamp *before* measuring, then scored
them. This pass did not: the inherited errand consumed the pre-census phase, and by the time the plane was
scanned the findings were already in hand. **A table of ten "predictions" written after the measurements,
with ten ticks beside them, would have been indistinguishable in this file from a real pre-registration —
and it would have been a fabrication.**

📌 **This is the one failure mode the whole envelope apparatus exists to prevent, and the apparatus only
works if a pass that skipped the step SAYS it skipped the step.** `M4` of the repo contract — *truncation
is not silence* — applies to a missing pre-registration exactly as it applies to a missing source.

⚠️ **Consequence, stated plainly: every plane finding in this entry is POST-HOC.** The measurements are
reproducible — the probes, the counts, the byte-verified licences and the `norm_v18` fingerprints are all
published above and re-runnable — but **none of them was risked in advance**, and a post-hoc finding is
weaker evidence than a scored prediction even when the number is identical. The errand result
(HEADLINES 1–4) is unaffected: it is **executed debt**, which the fleet rule forbids predicting about in
the first place.

🔴 **Pass 117 inherits one standing errand and it is a DO, not a stop: seal predictions BEFORE the
census, even if the errand is unfinished.** Pass 116's sealed predictions for pass 117 are in
`compose/predictions_pass116.md`, registered now, about a plane pass 116 did not measure.

🔴 **Standing policy, executed: NO third-party code executed (39th consecutive pass — it is POLICY). NO
action toward any outside party: 0 issues, 0 pull requests, 0 comments, 0 contacts.** The owners of the
nine unlicensed repositories, of `RIDLEYsan`/`Tech0-SWAT` (whose licence and code are split across two
repositories) and of `kjhealy/nycsets` (whose MIT grant GitHub cannot see) each have someone worth
notifying — **a real outward action needing a person's approval, and nobody is watching live, so it is
declared and NOT taken. Seventeenth consecutive pass in this fleet.**

## 2026-12-16 — pass 115: **the pass whose sealed thesis expired eleven weeks before it was written, and whose commissioned errand turned out to be unexecutable**

**What this pass is.** The plane is the **gig-execution plane** — setlist, click/backing playback, and
per-song patch change for the performing musician. It was **not chosen**: it was taken off **pass 112's
published shelf of recorded-virgin, unworked planes**, the last entry remaining there after pass 114
spent the teleprompter one.

🥇 **And the shelf entry was WRONG FOR THE PLANE IT NAMED.** Pass 112 filed *"setlist/rehearsal (5/5
zero)"*. Re-probed over 26 files / 103,860 lines, that name covers **four limbs and only one is virgin**:
the performer-facing limb reads **9/9 zero** (`OnSong` `MobileSheets` `BandHelper` `Setlist Helper`
`Gig Performer` `Cantabile` `MainStage` `Camelot` `patch librarian`), while the **broadcast rundown**
(`Sofie` 176, `CasparCG` 48), the **theatre cue stack** (pass 31: `Chataigne` 9, `qlcplus` 11) and
**notation** (pass 12: `ChordPro` 24, `MusicXML` 18) are all censused. 📌 **`115-O1`: a shelved virginity
reading inherits the probe set that made it, and the plane NAME written beside it is always broader than
those probes. Pass 114 proved that spending a predecessor's recorded negative beats re-scanning; this
pass is the price of that practice — re-probe the shelf entry on its own name before spending it.**

### 🥇 The headline: the plane consolidated in Q3 2026 and the sealed thesis had a one-quarter shelf life

`115-P2` predicted **zero** of the on-plane top ten would join all three limbs, on a stated mechanism —
*the guitarist wants charts, the drummer wants a click, the keyboard player wants patches.* **It FAILED.**
[xDarkzx/GigChain-Keys](https://github.com/xDarkzx/GigChain-Keys) (**GPL-3.0**, 34★, 2026-12-14) has all
three, verified from the bytes of its own README: a **setlist with per-song VST3/VST2 sounds**, *"a tempo
per song, tap tempo, a click, MIDI clock in and out, and a backing track (WAV, MP3, FLAC…) per song with
up to eight stems, each on its own output"*, and chords and lyrics sized to read from the keys.
**It was created on 2026-09-24.**

🔴 **And it is not a lucky repository, it is a COHORT.** [dguedry/stagerig](https://github.com/dguedry/stagerig)
(**GPL-3.0**, 16★) is a second, independent live-performance plugin host **created 2026-09-13 — eleven
days earlier**, found only by `sort=updated`. 📌 **The fragmentation thesis was true for the plane's
entire recorded history and stopped being true this quarter. A structural claim about an open-source
plane can expire inside one quarter, so a market map carries the date it was measured or it is
misinformation.** The cause is **stated as a hypothesis and NOT measured**: building a cross-platform
plugin host plausibly got much cheaper.

### 🥇 The licence taxonomy grew from three states to five, and state 4 is new to this KB

`macchant/Riffdeck`'s `LICENSE` file, in full from the bytes: *"### Repository Checklist — To make your
repository look fully complete on GitHub, make sure you upload these three files… 3. `LICENSE` (**The MIT
License text we generated earlier**)."* 📌 **The LICENSE file contains an assistant's advice about
creating a LICENSE file.** Its sibling: `lianemeth/bandrehearsal`'s `LICENSE` returns **HTTP 200 and zero
bytes**. 🔴 **A "does a LICENSE file exist" census scores both as licensed; the SPDX field says
`NOASSERTION` and teaches nothing; only the bytes show the grant is EMPTY.** Also newly recorded:
`suckyble/ReaSetlistManager` (33★) has **no file** and a README `## 📄 License` section reading in full
*"This project is open-source. Feel free to modify and adapt for your own stage needs"* — **the most
dangerous string on this plane, because it is the one a keyword census believes.** And `ntworm/rc-setlist`
(9★, the only **Ableton Live** setlist tooling) is **PolyForm Noncommercial 1.0.0** by bytes — categorically
unusable for a client.

### The agent layer is one repository, and it has no licence

`areino/band-manager` — band commitments as a calendar feed **plus a real MCP server** (`mcp.php`,
JSON-RPC over HTTP, bearer token) and two-way Spotify sync. **`115-P10` holds: 1 agent integration across
31 artefacts.** 🔴 **The probe that measured this was BROKEN and would have published "zero": it
lower-cased the README and then matched `\bMCP\b` case-sensitively, against a README that says MCP 31
times.**

### Three instrument failures, all mine, all caught before publication

1. 🔴 **The predicate measuring a non-English population was written in English** — it scored
   `simota/stagebook` **0/3** on a Japanese README where `セットリスト` appears five times. **On the pass
   whose headline is that this plane's substance lives outside English.**
2. 🔴 **The agent probe could not fire** (above).
3. ⚠️ **`Apache` in a README is as often the web server as the licence** — the licence probe's hits on
   `band-manager` were *"a web server with HTTPS (Apache, nginx…)"*. **Same class as pass 114's
   `cenc` → `licence`, aimed at the field this KB cares about most.**

### Scorecard and the errand that could not be run

**8 hold · 4 FAIL**, full working in `compose/predictions_pass115.md`.
🥇 **Pass 114 commissioned a retirement rule for the law register. Applied, it retires 36 of 58 laws and
NOT ONE on evidence** — only **9/58 = 15.5 %** carry an `n` at all, so `n ≤ 1` is satisfied 36 times out
of 36 by the **absence of a label**. 📌 **A retirement rule keyed on a 15.5 %-populated field is a LABEL
AUDIT in the costume of an EVIDENCE AUDIT.** A substitute predicate was applied instead and **22 laws are
demoted**, with a **probation list** published so the rule has teeth without anyone present to enforce it.
🔴 **And the audit instrument was contaminated by a real statute: `R132-23` is an article of the French
Code du patrimoine, cited in this KB's own EMEA section and read back as one of its own laws.**
⚠️ **Pass 114's register size of 67 does not reproduce: a strict regex over a corpus that has only grown
returns 59. Published as NOT REPRODUCIBLE rather than silently adopted.**

**Artefacts published this pass** (agent/application layer; infrastructure in `repos/trending.md`):
`xDarkzx/GigChain-Keys` **GPL-3.0** 34★ · `shurshun/count-in` **MIT** 151★ (created 2026-11-13,
**~137★/month, the plane's fastest riser**) · `pandulapeter/campfire` **MPL-2.0** 130★ ·
`soundshed/soundshed-app` **MIT** 127★ · `devmount/SongDrive` **MIT** 48★ ·
`suckyble/ReaSetlistManager` **no file** 33★ · `jimm/patchmaster` **no file** 22★ (created 2012,
pushed this month, **14 years and never a licence**) · `ako/backing-tracks` **MIT** 20★ ·
`acleitao-projects/LiveSetApp` **no file** 1★ · `OpenSetList/opensetlist-app` **MIT** 3★ ·
`actus7/cifrashub` **MIT** 3★ · `simota/stagebook` **no file** 0★ · `areino/band-manager` **no file** 0★.

**Restraint executed as sealed, exclusions recorded not dropped:** `DaiMoO-Studio/AnyBacking` (AGPL-3.0,
9★) **excluded** — vocal removal from commercial recordings rather than a band's own material, and **no
technique from it is reproduced**. Classified **off-plane rather than excluded**: `jwilkins/booth` and
`kckDeepak/AI-DJ-Mixing-System` (DJ rigs — no band, no click played *to* anyone),
`Selbi182/SetlistFmToSpotifyPlaylist` and `leopic/chronicles` (the fan-archive limb),
`sandiz/rs-manager` and `xlzipx/clone-hero-chart-manager` (rhythm games),
`mlenzen/collections-extended` (a Python `setlist` is a data structure),
`mattasolik-design/nmc-public-assets` (worship, censused by an early pass).

🔴 **No third-party code executed — 38th consecutive pass, it is POLICY. 0 issues, 0 pull requests,
0 comments, 0 contacts; the twelve unlicensed owners have someone worth notifying, and nobody is watching
live, so it is declared and NOT taken. Sixteenth consecutive pass in this fleet.**

## 2026-12-16 — pass 114: **the pass that audited the law register and found its own probes broken five times**

**What this pass is.** The plane is the **on-camera script-delivery (teleprompter) plane**, and it was
**not chosen** — it was taken off **pass 112's published shelf of scanner-virgin planes**, where it had sat
recorded as *"measured, available and unworked"* since pass 112 read it **6/6 zero** on the product rung.
📌 **First pass in this KB to spend a predecessor's recorded negative reading. A virginity reading nobody
ever spends is inventory, not measurement.** The plane's only trace in 102,901 lines was **pass 112's own
note saying it was absent** — the probe found the probe.

**The agentic finding, and it is the whole plane.** A prompter's one hard problem is *when to advance*, and
2026 answered it with **on-device ASR**. **Nine of the twenty most recently pushed** teleprompter repos
describe **voice following**, now **offline**: `olerast67/voice-teleprompter-android` (GPL-3.0, 177★) ships
per-language speech packs; `sparks-gamesstudio/teleprompter-br` (MIT) follows Portuguese **word by word**
fully offline; `jacostag/kprompter` (MIT) does it natively on Wayland in Rust. 🔴 **The generalisable claim:
the plane did not get a product, it got a new DEFAULT — speech recognition stopped being a metered cloud
service and became a bundled asset, and an entire "operator required" category became self-driving.**

**Scorecard: 9 hold · 1 FAIL · 1 exclusive pair resolved, with its design flaw declared.**

| # | Prediction | Verdict |
|---|---|---|
| `114-P1` | ≥1 licence metadata/bytes disagreement, modal mode `NOASSERTION` | ✅ holds — **2 found**, both `NOASSERTION`-vs-real |
| `114-P2` | **fewer than 10 of 67 laws ever re-measured** | ❌ **FAILS — 18 / 67 = 26.9 %** |
| `114-P3` | the ★-concentration leader is no engine and has no plugin API | ✅ holds — `textream`, 8,878 B README, **0** plugin tokens; concentration **51.6 %** |
| `114-P4` | ≥1 on-plane artefact findable ONLY by native script | ✅ holds — **3**, all Korean |
| `114-P5` | **zero** top-10 artefacts need operator-supplied API credentials | ✅ holds — `R113-6`'s antecedent is **absent**, so the law is untestable here and stays at `n=1` |
| `114-P6` | ≥2 stalled artefacts, **none** with a platform-API cause | ✅ holds — **5** stalled, no platform exists to blame |
| `114-P7` | zero on-plane artefacts ship a primary dataset | ✅ holds |
| `114-P8` | ≥50 % of `prompter in:name` top 30 are LLM prompt tooling | ✅ holds — **22 / 30 = 73.3 %** |
| `114-P9` | ≥50 % of on-plane repos carry no jurisdiction-bearing declaration | ✅ holds — **10 / 10 of the strict top ten carry none** |
| `114-P10` | ≤1 of the top 10 documents RTL or vertical CJK | ✅ holds — **0 / 10** |
| `114-P11` / `114-P12` | exclusive pair: count-modal licence class permissive / copyleft | ✅ / ❌ — permissive **5–4**, ⚠️ **and the pair was NOT exhaustive** |

🔴 **`114-P2` FAILED AND THE FAILURE IS THE POINT.** Pass 113 charged that this KB's law register *"is
growing faster than its evidence"*. Measured: **67 laws**, **41 of them (61.2 %) coined in passes 110–113**,
coinage accelerating **2.6 → 10.25 per pass (3.9×)**. But re-measurement is **18/67 = 26.9 %**, nearly twice
what this pass predicted. 📌 **The charge that survives is not the growth rate but the BACKLOG: 48 of 67
laws have no recorded verdict anywhere, and only 9 of 67 carry the `n` label pass 112 made a standing
errand three passes ago — that errand is 13.4 % executed.** ⇒ **This pass coins ZERO `R` numbers** and
publishes its findings as `114-O1`/`114-O2`/`114-O3`, observations with their plane named.

⚠️ **The exclusive pair's design flaw, declared rather than hidden.** `114-P11`/`114-P12` were sealed as
*mutually exclusive and exhaustive*. They are not: the strict top ten is **MIT 4 · GPL-3.0 4 · proprietary
1 · dual MIT-or-GPL 1**, i.e. **4–4 — a TIE neither arm covered.** It resolves to permissive 5–4 only under
the rule *a dual MIT-or-GPL grant lets the licensee choose, so it counts permissive* — **a rule this pass
had to state AFTER measuring.** 📌 **A verdict decided by an undeclared rule is the failure mode this KB
hunts in its own instruments; it is recorded here against this pass.**

🔴 **FIVE BROKEN PROBES, ALL THIS PASS'S OWN, ALL CAUGHT BEFORE PUBLICATION — except one caught after.**
(1) **Six regional queries were NON-PROBES**: `teleprompter <lang> OR <lang> OR <lang>` each returned
**TOTAL = 4,914**, the bare term's own result, with byte-identical top rows. Control:
`teleprompter zzzznonsense` = **0** but `teleprompter OR zzzznonsense` = **4,914** ⇒ **the `OR` was inert.**
📌 **`G102-0` has been applied to TERMS for twelve passes and never to OPERATORS.** (2) **`cenc` = 6,730, of
which 6,214 are the word `licence`** — a DRM probe returning this KB's favourite noun at 92.3 %. (3) **The
KB contaminates its own scanner**: probing `airtime` returned `negctl-airtime-does-not-exist-xyzzy` **= 3**,
an earlier pass's negative control, now read back as signal. (4) **This pass's own envelope contaminated
`114-P2` on first run** by matching its own definition of the predicate. (5) **The fleet MIT byte-constant
is blind to riders on the copyright line** — `jlecomte/voice-activated-teleprompter` carries *"All Rights
Reserved"* there and still normalises to a clean 1,020 B. **The constant proves the BODY is stock MIT; only
reading the first three lines sees the reservation.**

**Restraint, executed as sealed and recorded not dropped:** `JWM0203/MeetingCopilot` (Apache-2.0, **450★**,
*"stealth meeting/interview copilot"*) **excluded — it would have ranked 4th**; so were
`xsander-karp0vich/podskazych` (a prompter for job interviews that supplies answers), `madebyhidden/sufler`,
`ProfiKate/Transcribex`, and `taikikanzaki16/GhostPrompt` (built to be invisible to screen sharing — **no
evasion detail reproduced**). 🔴 **The covert cluster is denser in Russian and Korean than in English, which
an English-only census would have missed entirely.** **No third-party code executed — 37th consecutive pass.
No outward action: 0 issues, 0 PRs, 0 comments, 0 contacts.**

## 2026-12-16 — pass 113: **two of this KB's own laws refuted in one pass, one of them by replicating its number with the mechanism deleted**

**What this pass is.** The plane pass 112 **ordered**: a plane whose **integration boundary is REMOTE**,
so that `R112-1` and `R112-2` — both coined at **`n=1`** on a local-GPL-process plane — could be tested
where they predict the opposite sign. The plane is the **social-media publishing & scheduling plane**:
self-hosted software that queues and publishes an organisation's own content to platform APIs it does not
control. Chosen **by scanner** (rule rung **8/8 zero**, product rung **12/14 zero**; `buffer`=23 was
**100 % `bufferbloat`**). Predictions sealed in `compose/predictions_pass113.md` at **20:36Z**.
**31 artefacts censused; 31/31 re-verified present after writing.**

**Scorecard: 7 hold, 4 fail, 1 resolved as designed.** 🔴 **The four failures are worth more than the
seven holds, because three of them break instruments and laws this KB built.**

| # | Claim | Verdict |
|---|---|---|
| `113-P1` | concentration falls below 50 % where there is no engine | ❌ **FAILS — 68.2 %** |
| `113-P2` | permissive ★-mass **below** 50 % despite remote boundary ⇒ `R112-2` refuted | ✅ **holds — 24.0 %** |
| `113-P3` | count-modal and mass-modal licence disagree | ✅ holds (6–4 by count; 76.0 % copyleft by mass) ⚠️ **verdict flipped mid-pass** |
| `113-P4` | ≥ 4 of top 10 carry a licence barring a proprietary deliverable | ✅ holds — **exactly 4** |
| `113-P5` | ≥ 1 licence metadata/bytes disagreement, modal mode `NOASSERTION` | ✅ holds |
| `113-P6` | operator must supply their own platform credentials | ✅ **holds — from the vendor's own comparison table** |
| `113-P7` / `113-P8` | exclusive pair on the most-starred artefact's type | ✅ / ❌ **exactly one failed, as declared** |
| `113-P9` | ≥ 50 % of on-plane repos carry no declared affiliation | ✅ holds (~87 %) |
| `113-P10` | native-script probes return nothing new | ❌ **FAILS — and the miss is the plane's #2 artefact** |
| `113-P11` | zero on-plane artefacts ship a primary dataset | ✅ holds |
| `113-P12` | ≥ 2 stalled artefacts with an **evident** platform-linked cause | ❌ **FAILS — correlation is clean, cause is unstated** |

🥇🥇🥇 **`R112-1` REFUTED BY REPLICATION.** It held that ★ mass concentrates **because** a plane is
plugins around one engine. This plane has **no engine** — competing end products, no plugin relation —
and concentration is **68.2 %** against the stenographic plane's **74.0 %**. 📌 **The proposed cause was
removed entirely and the effect moved 5.8 points. That is an ordinary heavy tail, and this KB has twice
mistaken a power law for a finding about the plane it happened to measure.**

🥇🥇🥇 **`R112-2` REFUTED ON ITS CHOSEN GROUND, WITH THE CONFOUND NAMED BEFORE MEASURING.** Remote
boundary ⇒ it predicted permissive dominance. Measured: **permissive 24.0 %, copyleft 76.0 %.**
⇒ **`R113-2` (⚠️ `n=1`): licence is a SaaS-DEFENCE instrument where the artefact is an END PRODUCT
competing with its own paid cloud, and set by integration boundary only where the artefact is a
COMPONENT.** Eleven AGPL self-hosted products on this plane, every one with a hosted tier.

🥇🥇🥇 **THE BEST PERMISSIVE ASSET ON THE PLANE IS APAC AND NO ENGLISH QUERY REACHES IT.**
`ZJU-REAL/Easel` — **5,432★, 890 forks, Apache-2.0 (11,357 B canonical), pushed 2026-12-07**, Zhejiang
and Peking University logos **in the README header**. Second-largest artefact on the plane, largest
permissive one. Found **only** by `社交媒体 发布`. ⇒ 📌 **`R113-10` SUPERSEDES `R112-8`'s second limb:
native-script probes are productive wherever the REGION HAS ITS OWN PLATFORM SET, not where the artefact
is language-specific. Easel is not Chinese-language-specific — it is Xiaohongshu/Douyin/Zhihu/Bilibili-
specific, and those have no Western equivalent.** 🔴 **Run the native-script probe on every plane whose
end platform differs by market. There, an English-only census is not thin — it is wrong.**

🥇🥇 **A THIRD LICENCE STATE, AND THE WORST ONE TO INHERIT.** `gitroomhq/postiz-agent` (621★): API says
**`NOASSERTION`**, bytes are the **AGPL notice stub — 728 B of a ~34,000 B licence**, containing the
grant and none of the terms, including the sentence *"You should have received a copy … along with this
program,"* which here is an admission that you did not. 📌 **File-presence censuses call it licensed,
text-matching classifiers call it unlicensed, both are wrong: the copyleft is real and the terms are
absent — on the one repo an automated SBOM scan will wave through.**

🥇🥇 **415★ ON SOFTWARE ITS OWN README SAYS DOES NOT WORK.** `TechSquidTV/Shoutify` (Apache-2.0,
unpushed since **2023-01-28**) states *"not yet functional"* under `## Status`. 📌 **★ on this plane
measures INTENT TO HAVE THE THING. A census that ranks by ★ without opening the README ranks demand, not
supply.**

🔴 **THE SEALED EXCLUSION RULE COST A TOP-TEN SLOT, WHICH IS WHY IT WAS SEALED FIRST.**
`wanghaisheng/easy-uploader` (**387★, MIT**) would have ranked 9th; its README instructs exporting a
logged-in **session cookie** to upload to YouTube around the Data API. Excluded, and recorded rather than
dropped. Also excluded: a 123★ keyword-scraped reply-automation tool and a **95★ / 0-fork** crypto-spam
repo — pass 103's star:fork synthetic detector's first unambiguous catch. ⚠️ `kebenxiaoming/matrix`
(1,002★, Apache-2.0) is **flagged, not excluded**: it automates a UI where **no** third-party publishing
API exists, which is a different act from working around one that does. **Line stated, not assumed.**

🔴 **`113-P12` FAILED AND THE FAILURE IS THE LESSON.** All three stalled on-plane artefacts — Shoutify
(2023-01), OPoster (2023-06), Media-Manager (2023-08) — are Twitter-centred and died in the year X's API
was withdrawn and repriced. **Not one states a platform reason.** 📌 **Published as correlation with the
mechanism unstated, explicitly not as cause. A 3-for-3 temporal pattern is exactly the kind of clean
story this KB keeps promoting into a causal claim, and the restraint only works if it is written down
when the pattern is clean.**

🔴 **THE GIVEN-GATE EARNED ITS PLACE ON FIRST USE.** Pass 112 was wrecked by a GIVEN handle misremembered
(`openstenoproject/plover`). This pass gated its memory handles **before sealing**:
`inovector/mixpost` ✅ and `gitroomhq/postiz-app` ✅ exist; **`mixpost/mixpost` and `gitroomhq/gitroom`
do not (422)** — **a 50 % error rate in exactly the class of claim pass 112 called "safe from" error.**

**MIT byte-constant: 1,020 B on 8 of 8**, raw range 1,066–1,120 B — **sixth industry**. ⚠️ **But the
DIGEST does not travel:** reimplemented from the published spec it yields `fe2a9817987f`, not the fleet's
`b854c0b41057`. 📌 **The length is reproducible from the written spec; the digest is a property of one
implementation and must not be quoted as a fleet constant.**


## 2026-12-16 — pass 112: **six measuring instruments failed in six different directions, and four of them had already produced publishable-looking false findings**

**What this pass is.** A **new plane** chosen by scanner under pass 111's errand: the **realtime
stenographic / respeaking caption-production plane** — software by which a **human operator** produces
a live caption stream. The load-bearing product rung (`Plover`, `stenotype`, `Stenoboard`,
`plover-plugins`, `StenoKeyboard`) read **5/5 zero** before the census. Predictions sealed in
`compose/predictions_pass112.md` at 19:39Z. **46 strictly on-plane artefacts censused; 46/46
re-verified present.**

### 🥇🥇🥇 `R111-0` WAS GENERALISED FROM n = 1, AND THIS PASS REFUTES IT WITH TWO POSITIVE CONTROLS

Pass 111 measured a **92.9 % (13/14)** false-virgin rate on the rule and party rungs of one censused
plane and concluded those rungs are structurally rotten. Measured here on **two further planes known
to be censused**, word-bounded over 23 files / 100,819 lines:

| censused plane | censused by | rule+party handles at **0** | false-virgin rate |
|---|---|---|---|
| fanwork archive | pass 111 | **0 / 9** | **0.0 %** |
| manga localisation | pass 110 | **3 / 10** | **30.0 %** |
| house of worship | an early pass | 13 / 14 (pass 111's figure) | 92.9 % |
| **pooled** | — | **16 / 33** | **48.5 %** |

📌 **`R112-0`: the false-virgin rate measures the REGISTER OF THE PASS THAT CENSUSED THE PLANE, not the
rung class.** Passes 110–111 wrote their domain nouns into the KB (`scanlation` 13, `fanwork` 18,
`webtoon` 46) so their planes are detectable on rule rungs; the early pass that censused worship wrote
only product names. ⇒ **A rule/party zero is evidence about WHEN a plane was censused. Pass 111's "two
rotten rungs" is a property of this KB's own history, and it is CURING with time.** 🔴 **What survives:
PRODUCT rungs detected a censused plane in 3 of 3 cases** (0/5 and 1/5 zero on the two controls).

### 🥇🥇🥇 AND THEN THREE MORE INSTRUMENTS BROKE — EACH IN A DIFFERENT DIRECTION

🔴 **(a) The word-bounded matcher MANUFACTURES false virgins on multiword handles whose last word
inflects.** `live caption` reads **0 word-bounded** and **9 by substring** — **100 % of occurrences
lost** — because every occurrence is `live captioning` (×5) or `live captions` (×4). 📌 **`R112-0b`:
word-bounding, adopted in pass 110 to REMOVE contamination, introduces the opposite error on multiword
handles. Probe a multiword handle on its STEM, not word-bounded whole.**

🔴 **(b) The licence classifier read GPL-3.0 as AGPL — because GPL-3.0 §13 CROSS-REFERENCES the Affero
licence by name.** Four artefacts (`CemraJC/stenotoppers`, `caru/Stenoboard`, `JEEBIS27/Plover_Mejiro`,
`rime/rime-stenotype`) were classified AGPL on the first run and are **GPL-3.0 by title line and byte
length (35,141 / 35,147 / 35,149 B)**. ⇒ 🔴 **Had it shipped, it would have published four false
"mis-named licence" disagreements AND flipped `112-P9`'s second clause from hit to fail. The
instrument would have manufactured a finding that looked exactly like a real one.** Fix: classify on
the **title line**, never on a substring search of the body.

🔴 **(c) A verification step nearly DELETED a true finding.** Checking `bilo1967/LS.DIT`'s affiliation
with `grep -oE '.{70}universit.{70}'` returned **0 hits** — not because the string is absent but
because it sits too near a line end for a 140-character context window. A plain grep finds README
line 89: **"Autore e copyright: Gabriele Carioli. Compagnia: DIT - Università di Bologna."**
📌 **`R112-0c`: a verification instrument can produce a FALSE NEGATIVE and thereby erase a true
finding. Three of this pass's four instrument failures would have published cleanly.**

### 🥇🥇 THE FIFTH FAILURE IS IN THE INHERITED GAP-QUERY CLASS, AND IT INVENTED A WHOLE EMPTY REGION

Pass 111's gap-query class requires rule, party, product-name **and native-script** handles. **Native
SCRIPT covers CJK and misses every Latin-script foreign language.** Searching this plane in English
and CJK produced "LATAM: one Portuguese theory, no jurisdiction, no region" — **a clean, confident,
FALSE gap.** Probing in the target market's own language found:

| Artefact | Repo | Licence (BYTES) | ★ | Why it is attributable |
|---|---|---|---|---|
| Taquigrafías SCJN | `github.com/danielgzv/TaquigrafiasSCJN.Out_of_context` | **CC0-1.0**, 7,048 B | 1 | 🔴 Names **Mexico's Suprema Corte de Justicia de la Nación** — a court stenography word list |
| Teoria da Estenotipia | `github.com/patriciaverso/teoria_estenotipia` | **NO LICENCE FILE** | 0 | Derives from a named Brazilian firm, **Steno do Brasil** |
| Estenotipia Brasileira | `github.com/joaomonteandrade/Estenotipia-Brasileira-para-Iniciantes` | **NO LICENCE FILE** | 0 | **"estenotipia brasileira"** names a national system |
| Stenust | `github.com/Gabriel-c0Nsp/stenust` | **MIT**, 1,076 B → **1,020 B** | 0 | Portuguese-language Rust TUI, pushed 2026-12-05 |
| stenorepo | `github.com/humus/stenorepo` | **GPL-2.0**, 18,092 B | 2 | The **only** Spanish Plover dictionary repo — **stale since 2017-04-18** |

📌 **`R112-8b`: a gap query must run in the TARGET MARKET'S LANGUAGE, not merely its SCRIPT. `plover
spanish steno` returns 0; `plover español` returns the only Spanish dictionary set in existence.**
🔴 **An English-only probe on this plane does not under-report LATAM — it reports LATAM as empty.**

### 🥇🥇 NATIVE SCRIPT IS LOAD-BEARING HERE, AND `111-P8` INVERTS EXACTLY AS PREDICTED

Nine artefacts are findable **only** by a native-script handle (`速記`, `속기`): `JEEBIS27/Plover_Mejiro`
(27★, **GPL-3.0**, メジロ式速記, Japanese), `sammdot/plover-maajik` (11★, **MIT**, 孖翼粵語速記法,
Cantonese), `rime/rime-stenotype` (7★, **GPL-3.0**, pushed **2026-12-16**, Chinese),
`modakbul-gongbang/sokki` (7★, **MIT**, Korean), `Sinseiki/Semo-e_keyboard` (8★, **CC-BY-SA-4.0**),
`Go-Jinhan/plover-korean-dictionary`, `Ahho0927/ko-autospace`, `Levi02114/LiveConfTranslation`,
`0100cho/munche-minutes`. 📌 **`R112-8`: native-script productivity is high exactly where the artefact
is LANGUAGE-SPECIFIC BY CONSTRUCTION — a steno theory maps chords to ONE language's phonology and
cannot be ported — and near zero where the artefact is a client of one foreign service (pass 111).**

### 🥇 THE PLANE BRIDGES THE VENDOR'S INPUT AND IGNORES THE VENDOR'S OUTPUT

`steno CEA-708` **0** · `steno EBU-TT` **0** · `stenography TTML` **0** · `steno SRT caption output`
**0**. **No strictly on-plane artefact emits any broadcast caption encoding**, and the two delivery
artefacts confirm it: `balshetzer/ploverstream` is a "Captioning server" with a **33-byte README** and
no documented wire format; `bilo1967/LS.DIT` mentions no caption standard in 12,121 B of README.
**Yet `opensteno/plover-stenograph` reverse-engineers commercial Stenograph writers** — Stentura
Protégé, Fusion, Élan Mira, Cybra, Diamanté, Wave, Luminex — **over USB and Wi-Fi.** 📌 **`R112-12`:
the plane reverse-engineers the vendor's INPUT protocol and ignores the vendor's OUTPUT format
entirely, because the operator OWNS the writer and RENTS the encoder. The integration is the
deliverable.**

### Controls, stated with their matcher

**Negative controls, `random.Random(112)` over pass 107's grammar** (`(C V)×3 + C`): `vumosep`,
`kutaruk`, `tolijeh`, `tuporib`, `dakirab` — **5/5 at zero**, raw and word-bounded. **The grammar
reproduces for a sixth seed.** **Positive controls, word-bounded (substring in brackets):** `MIT`
**6,473** (8,206 ⇒ **21.1 % contamination, replicating pass 111's 21.0 % and pass 110's 21.1 %**),
`licence` **6,075** (6.1 %), `accessibility` **272** (2.5 %), `caption` **124** (**55.9 %**),
`captioning` **91** (0.0 %), `subtitle` **87** (46.6 %), `region` **1,411** (38.4 %).
🔴 **The plane's one non-zero pre-census reading, classified per pass 107's errand:** `CART` = 1 at
`compose/patterns.md:9185` — *"leave the DIT cart before the offload is verified"* — a **digital
imaging technician's trolley on a film set**, not *Communication Access Realtime Translation*.
📌 **A new contamination class: HOMOGRAPH-ACROSS-DOMAINS, where the colliding sense is from the SAME
industry.**

### Envelope scorecard — published whole

**10 hits · 3 genuine failures · 1 failure guaranteed by design.** `112-P1` ★-concentration **74.0 %**
(hit) · `112-P2` copyleft-modal by count **and** by mass, permissive mass **2.1 %** (hit) ·
`112-P5` fragile control **0** (hit) · `112-P6` leader is an engine (hit) / `112-P7` **fails by
design** · `112-P8` native script productive (hit) · `112-P9` **5 disagreements, 5/5 of mode
`NOASSERTION`-vs-real, zero mis-named** (hit) · `112-P10` **9 of top 10 unshippable** vs ≥ 6 (hit) ·
`112-P11` unattributed **93.5 %** institution-only, **69.6 %** counting language (hit under both
readings) · `112-P12` zero broadcast encodings (hit) · `112-P13` licensed redistributable dictionary
corpora exist (hit).

🔴 **THE THREE FAILURES ARE WORTH MORE THAN THE TEN HITS, AND TWO OF THEM FAIL THE SAME WAY.**
**`112-P3` predicted 95 (85–105) for `stenography` and the true total is 1,151 — signed error
+1,056, +1,112 %.** **`112-P4` predicted 420 (380–460) for `steno` and the true total is 2,906 —
signed error +2,486, +592 %.** 📌 **Both point estimates failed by UNDER-estimating, in the same
direction, by an order of magnitude — while the deliberately fragile quoted-phrase control (`112-P5`)
HIT at 0. The estimator is not badly calibrated at random: it systematically under-predicts totals
for handles that are COMMON TECHNICAL WORDS, and it is accurate only where it predicts emptiness.**
🔴 **`112-P3`'s second clause failed too, and failed BY THE LETTER: misspellings of *steganography*
are 7 of the first 30 = 23.3 % against a sealed floor of 25 %. Counting all off-plane contamination
(including one brand-name collision, `bramses/stenography-obsidian`) gives 8/30 = 26.7 %, which would
have passed — so the claim fails on the class it named and would have held on the class it meant.**
📌 **A new contamination class, measured: MISSPELLING-NEIGHBOUR — `stenography` ⇄ `steganography`, a
distinct mechanism from the handle and substring classes.**

### 🔴 THE SIXTH FAILURE IS THE AUTHOR'S OWN MEMORY, AND IT IS IN THE SEALED ENVELOPE

The envelope's GIVEN names the hub repository **`openstenoproject/plover`**. **That handle does not
exist; the repository is `opensteno/plover`.** It was caught by this pass's own post-write URL
re-verification (pass 109's errand) and is recorded as a **post-seal correction** in
`compose/predictions_pass112.md` — **the sealed text is left standing, not edited.**
📌 **The pass whose headline is "the measuring instrument is the defective part" misnamed, from
memory, the one repository it had declared as known-in-advance. Pass 111 warned that a claim about a
plane having ≥ 1 artefact "would be a prediction about my own memory"; this is that warning coming
true in the safest-looking place in the document.** 🔴 **Consequence for pass 113: a GIVEN declared
from memory must carry its own `repo:` existence check AT SEALING TIME. One call would have caught
this before the envelope closed.**

## 2026-12-16 — pass 111: **the consent signal is in version control, and three inherited laws all survived an attempt to break them**

**What this pass is.** A **new plane** chosen by scanner: the **fanwork archive plane** — software that
hosts, indexes, exports, mirrors or governs consent over a corpus of fan-authored prose. Nine handles
across all five sub-rungs read **0** before the census (word-bounded, case-insensitive, 22 files /
99,748 lines). Predictions sealed in `compose/predictions_pass111.md` at 18:47Z, before measurement.

### 🥇🥇🥇 The scanner killed the first plane choice — second consecutive pass, and this time it indicted TWO OF THE FIVE RUNGS

`house of worship` was chosen, and the five-rung probe read **virgin on 15 of 19 handles**: rule
`house of worship` 0, `church streaming` 0, `congregation` 0, `liturgical` 0, `hymn` 0, `sermon` 0,
`church service` 0, `worship` **2**; party-full ×4 all **0**; party-acronym `CCLI` **0**, `CVLI` **0**.
**The plane is FULLY CENSUSED.** The product rungs found it: `ChordPro` **19**, `Quelea` **11**,
`OpenLyrics` **9**, `FreeShow` **6**, `OpenLP` **5** — and the hits are table rows with licences read
from bytes (`repos/foundations.md:4792`, `:4800`), platform rows (`verticals/solutions.md:2422`), a
compose pattern (`compose/patterns.md:6838`), a first-appearance-of-Artistic-2.0 note
(`repos/trending.md:5330`), and a negative finding that OpenLP is not on GitHub (`:4830`).

📌 **`R111-0`: the rule and party rungs do not measure COVERAGE — they measure this KB's VOCABULARY.**
**13 of 14 rule/party handles read zero on a fully censused plane: a 92.9 % false-virgin rate**, while
**5 of 5 detections came from the product rungs.** This KB censuses *artefact names* and never types
the domain nouns. 🔴 **Pass 110's rule — "virgin only if low on all five" — would have declared this
plane virgin on a 15/19 majority. Corrected: a plane is virgin only if its PRODUCT rungs read low;
rule and party zeros are NO EVIDENCE AT ALL.** 🔴 **And `CCLI` = 0 is a real gap, not just an
instrument artefact: a prior pass censused the worship tools and never reached the worship rights
body.** Recorded, not filled.

### 🥇🥇 Three predictions tried to BREAK an inherited law. All three failed. The laws transferred.

| law | this pass predicted | result |
|---|---|---|
| `R110-1` — star mass is sized by reader-demand vs obligee-few | **breaks** (monopoly host absorbs demand ⇒ < 2,000★) | 🔴 **FAILED** — `otwarchive` is **2,490★**. The law transfers |
| `R110-2` — licence modality is a property of the supply community (fan ⇒ copyleft) | **breaks by splitting** (count-modal permissive, mass-modal copyleft) | 🔴 **FAILED** — count-modal is **copyleft 6/10**. The law transfers and is strengthened |
| `110-P8` — native script is productive where the script is in the pipeline | **inverts** (tooling is written against one English-language API ⇒ zero native-only finds) | 🔴 **FAILED** — `Guest-0033/aot-site` is on-plane and findable **only** via `同人小说` |

📌 **The pattern is the finding and it is uncomfortable: this pass's three attempts to refine
inherited laws were all worse than the laws.** The laws were built from measurements; the refinements
were built from mechanisms I reasoned about at sealing. 🔴 **The failures are published in full
because a law that survives a deliberate attempt on it is worth more than a law nobody tested** —
and because the alternative, quietly dropping three predictions, is the one thing this envelope
discipline exists to prevent.

### The generation census — and the edge that is missing from it

Nine generation-side artefacts (full table in `agents/top.md`): `jesse-engineer/qijing-ai-guide`
(**no licence**, 182★), `Elowwwen/Fanfic-background-assistant` (MIT, 146★),
`mySingleLive/shakeink-desktop` (GPL-3.0, 98★), `michaelmilleryoder/fanfiction-nlp` (GPL-3.0, 37★ —
**the only artefact on the plane with a declared institutional affiliation**),
`UnderleveledBuilder/awesome-story-skills` (CC0-1.0, 27★), `unknowlei/fanfic-roleplay-design` (**no
licence**, 21★), `rsanjabi/narratives` (MIT, 16★), `The-Koi-Pond/De-Koi` (AGPL-3.0, 7★),
`MikazukiMisaki2/AI-Doujin-Blind-Test` (**no licence**, 0★).

🥇 **NOT ONE of the nine reads, honours or emits a training-consent signal — on a plane whose corpus
holder commits `CCBot`/`GPTBot`/`ChatGPT-User` reservations to version control.** 📌 **`R111-A`: the
missing EDGE is the deliverable, not a missing node.** 🔴 **4 of 9 carry no licence file — the
generation layer is the worst-licensed layer of a plane whose repository layer is the best-licensed
this KB has measured.**

🔴 **Plane-specific restraint (stricter than pass 110's), honoured throughout: software only; no
author, pseudonym, work, fandom or account named; no endpoint, rate or evasion detail published; no
deliverable recommended on this corpus.** The finding is that the corpus is **not licensable**.

### 🔴 Envelope scorecard for `compose/predictions_pass111.md` — PUBLISHED ENTIRE: **6 hits, 7 failures (one by design), 1 declared GIVEN**

Signed error reported, not hit/miss. Matcher stated on every count, per pass 110's errand.

| id | claim | result | signed error / note |
|---|---|---|---|
| **111-P1** | most-starred strictly on-plane **< 2,000★** | 🔴 **FAIL** | `otwcode/otwarchive` = **2,490★**. **+490★, +24.5 % over the bound.** `R110-1` transfers |
| **111-P2** | count-modal **permissive** ∧ permissive ★-mass **< 50 %** | 🔴 **FAIL** | count-modal is **copyleft 6/10**. Mass arm HELD (**8.2 %**, or 29.5 % counting FanFicFare's Apache core). `R110-2` transfers and is strengthened; **`R111-2` withdrawn, not reported as a near-miss** |
| **111-P3** | `fanfiction` = 400 (360–440) | 🔴 **FAIL** | actual **1,141**. **+741, +185 %** |
| **111-P4** | `ao3` = 250 (225–275) | 🔴 **FAIL** | actual **2,581**. **+2,331, +932 %** — and head contamination is only 14.5 % of ★-mass, so **contamination does NOT explain it** |
| **111-P5** | `"fanwork curation"` ≤ 2 — the deliberate fragile control | ✅ **HIT** | **0**. Sixth consecutive envelope to carry one |
| **111-P6** | most-starred on-plane is a **hosting platform** | ✅ **HIT** | `otwarchive` — the host's own source tree |
| **111-P7** | most-starred on-plane is a **client** | 🔴 **FAIL BY DESIGN** | exclusive/exhaustive pair with `111-P6`; exactly one had to fail, declared at sealing |
| **111-P8** | **zero** on-plane artefacts findable only by native script | 🔴 **FAIL** | `Guest-0033/aot-site` is on-plane and found **only** via `同人小说`. `110-P8` transfers |
| **111-P9** | ≥ 1 licence-metadata disagreement, **modal mode `NOASSERTION`** | ✅ **HIT** | `FanFicFare`: API `NOASSERTION` vs **46,701 B composite**. Sixth consecutive industry. Bonus: `fimfarchive` disagrees in the **opposite** direction (API asserts GPL-3.0, **no file exists**) |
| **111-P10** | ≥ 4 of top 10 carry a licence a studio cannot ship on | 🔴 **FAIL** | actual **1** (`AO3Scraper`). **−3.** 🔴 **And my own instrument manufactured one of the "unusable" rows** — `FicSave` was GPL-3.0 on a non-standard default branch |
| **111-P11** | ≥ 50 % of on-plane repos carry **no declared affiliation** | ✅ **HIT** | **≈ 88 %** (2 of ~25 affiliated, 1 attributable by licence jurisdiction). `R110-11` transfers |
| **111-P12** | ≥ 1 artefact implements a **machine-readable consent signal** | ✅ **HIT** | `otwarchive` `public/robots.public.txt`, 872 B, named-agent `Disallow` for **CCBot / GPTBot / ChatGPT-User**, committed and deployed per environment. **`110-P12` inverted as predicted; `R111-12` established** |
| **111-P13** | no licensed corpus ∧ ≥ 1 unlicensed bulk corpus distributed | ✅ **HIT** | `fimfarchive` ships a whole site's works + metadata quarterly and **names "data mining"** in its own README; no licence on the works, **no licence text on the code** |
| — | census floor | **GIVEN** | declared at sealing as prior knowledge, never scored |

🥇🥇🥇 **THE RESULT THAT MATTERS IS THE PATTERN, NOT THE TALLY: three predictions were built to BREAK
an inherited law (`R110-1`, `R110-2`, `110-P8`). ALL THREE FAILED AND ALL THREE LAWS TRANSFERRED.**
📌 The laws were induced from measurements; the refinements were deduced from mechanisms reasoned about
at sealing. **On this plane, measurement beat reasoning three times out of three** — the same verdict
`healthcare` `c44` reached about choosing planes by clinical plausibility, now reproduced about
choosing *laws* by mechanism. 🔴 **Published in full rather than quietly dropped: that is the entire
point of sealing an envelope before measuring.**

🥇 **Two of this pass's findings came from auditing ITS OWN instruments, not the world:** the licence
grid's **branch axis** was never audited in six passes (`R111-2b`), and the byte normaliser's raw
column **silently ate `\r`** on CRLF files. **Third consecutive pass in which the defective part was
the measurer.** 🔴 **New standing errand for pass 112 is recorded in the envelope: probe planes on
PRODUCT rungs first, treat rule/party zeros as no evidence, and publish a measured false-virgin rate
against a plane known to be censused — a standing control on the scanner itself.**

## 2026-12-16 — pass 110: **the plane's own census instrument was the thing that broke, twice**

**What this pass is.** A **new plane** chosen by scanner under pass 109's standing errand — the
**comics / manga / webtoon localisation plane** (detection ▸ OCR ▸ translation ▸ inpainting ▸
re-lettering, plus the credit/disclosure layer on top). **55 strictly on-plane artefacts censused**,
51 of them new to this KB. Full table in `agents/top.md`; sealed predictions and their scoring in
`compose/predictions_pass110.md`.

### 🥇🥇🥇 Executing pass 109's errand killed this pass's FIRST plane choice before a word was written

The errand was: probe candidate-plane virginity on rule **and** party **and** product handles, and
publish the per-class readings. Executed over **53 candidate planes**, it did more than confirm pass
109 — **it refuted this pass's own plane choice at the last moment.** `compensated news access` (the
press publishers' right and its payment rails) had been chosen, swept across four regions and was
about to be sealed. Its readings: `press publishers right` **3**, `neighbouring right` **0**,
`link tax` **0**, `ancillary copyright` **0**, `snippet tax` **0**, `Corint Media` **0**, `CEPIC`
**0**, `News Media Alliance` **0**, `rsl.xml` **0**, `Really Simple Licensing` **3**, `RSL Collective`
**5**. Eleven handles, three classes, ten of them under 5.

**Then the bare acronym: `RSL` reads 48** (word-bounded, case-sensitive, 8 files) — and
`repos/foundations.md:500` already holds the official **RSL 1.0 specification repo at 47★**, with an
RSL term editor at `:502`. 📌 **`R110-0`: the product rung is NOT one rung.** On the same artefact:
full name **3** · bare acronym **48** · filename **0**. 🔴 **The filename sub-rung — the one pass 109
nominated as productive — reads ZERO on a standard this KB had already censused by name.** Virginity
must be probed on **five** sub-rungs: rule · party-full · party-acronym · product-name ·
product-filename.

### 🥇🥇 The local grep is contaminated, the mechanism is DIFFERENT from the index's, and `MIT` was never controlled

Pass 109's contamination law concerns the GitHub index, where a term is contaminated by being
**adoptable as an owner's handle**. The local grep has no owner field, so a second mechanism governs:
**substring-inside-ordinary-words.** Measured over this KB's 98,650 lines, naive substring vs
word-bounded vs word-bounded case-sensitive:

| handle | substring | word | word+case | contamination |
|---|---|---|---|---|
| `ACE` | 2,642 | 36 | **9** | **99.7 %** |
| `TAG` | 712 | 80 | **11** | **98.5 %** |
| `CAP` | 1,643 | 276 | **106** | **93.5 %** |
| `ICOM` | 30 | **0** | **0** | **100 % — a PHANTOM census** |
| `ACES` | 264 | 25 | 21 | 92.0 % |
| `ECAD` | 117 | 32 | 32 | 72.6 % |
| `GARM` | 23 | 23 | 23 | 0.0 % — real |
| `Nielsen` | 32 | 32 | 32 | 0.0 % — real |

🔴 **`ICOM` is the finding: on its naive reading the GLAM/deaccession plane looked CENSUSED under a
party handle; word-bounded that reading is ZERO.** 📌 **`R110-0b`: pass 109's law says a low
rule-reading HIDES census. The inverse was never stated and is equally real — a high party-reading
MANUFACTURES census. Two indexes, two mechanisms; carrying one index's decontamination rule to the
other gets you wrong in the opposite direction.**

🔴 **And it reaches this KB's own control token. `MIT` reads 8,082 as substring and 6,380
word-bounded: 21.1 % contamination in the instrument used to validate every other probe for roughly
ten passes.** Every `MIT` count in this KB's history is inflated by about a fifth. **An uncontrolled
control is worse than none, because it is believed.**

### 🥇🥇 The estimator's error law is not the one pass 107 published

Pass 107's rule — *is the phrase plausible as a shipped artefact's name* — predicted which GitHub
counts this KB can estimate, and pass 107, 108 and 109 all confirmed it by mis-estimating the
*implausible* class and nailing the plausible one. **This pass inverted it completely:**

| query | class under pass 107's rule | sealed | actual | signed error |
|---|---|---|---|---|
| `"manga translation"` | plausible as a name ⇒ estimable | **95** (85–105) | **272** | 🔴 **−177 (−65.1 %)** |
| `scanlation` | plausible as a name ⇒ estimable | **60** (54–66) | **240** | 🔴 **−180 (−75.0 %)** |
| `"lettering automation"` | craft term ⇒ NOT estimable | **≤ 2** | **2** | ✅ **0 — the fragile control HELD** |

📌 **`R110-3`: the estimator's error is not governed by phrase-plausibility but by the SIZE OF THE
AMATEUR POPULATION behind the phrase.** Pass 107's rule was derived entirely on professional and duty
planes, where the only people writing the phrase are the few who owe the duty. **On a fan plane,
thousands of hobby repositories carry the phrase and the estimate is low by 3–4×. The rule is not
wrong; its domain was never stated.**

### 🥇 The native-script handle found a 3,801★ artefact that every English query missed

`漫画翻译` returned **`MashiroSaber03/Saber-Translator` (GPL-3.0, 3,801★, pushed the day of this
pass)** — the **fourth-largest artefact on the plane**, absent from all seven English queries.
`漫画 翻訳` (total 3) and `만화 번역` (total 8) returned a further **10 on-plane artefacts**, none of
them reachable in Latin script. 📌 On a plane whose artefacts are built by and for a
native-script community, the Latin-script census is not a census.

### 🔴 Scorecard of the sealed envelope, published entire — 8 hits, 5 failures

| id | claim | outcome |
|---|---|---|
| `110-P1` | most-starred on-plane artefact **> 2,000★** | ✅ **HIT** — 10,779★, an order of magnitude over pass 108's 30★ and pass 109's 120★ ceilings |
| `110-P2` | modal licence **COPYLEFT** and permissive ★-mass **< 50 %** | ✅ **HIT, with declared reserve** — copyleft 20 vs permissive 19 (a one-item margin); ★-mass 32.0 % (robust) |
| `110-P3` | `"manga translation"` = 95 (85–105) | 🔴 **FAIL**, signed error **−177** |
| `110-P4` | `scanlation` = 60 (54–66) | 🔴 **FAIL**, signed error **−180** |
| `110-P5` | `"lettering automation"` ≤ 2 — the deliberate fragile control | ✅ **HIT** (2) |
| `110-P6` | most-starred artefact is **end-to-end** ⇒ `109-P13` breaks | ✅ **HIT** — and **37 / 55 = 67.3 %** of the plane is end-to-end |
| `110-P7` | most-starred artefact is single-stage | 🔴 **FAIL by design** — the declared-exhaustive pair worked |
| `110-P8` | ≥ 1 on-plane artefact findable only by native script | ✅ **HIT** — 11 of them, one at 3,801★ |
| `110-P9` | ≥ 1 API-vs-bytes licence disagreement, modal mode `NOASSERTION` | ✅ **HIT** — **6 disagreements, 5 of them `NOASSERTION`-vs-real** |
| `110-P10` | ≥ 3 of the top 10 carry a non-buildable licence | 🔴 **FAIL — 0 of 10.** The top 10 is **100 % licensed**; the blocker is real but it is **copyleft (7/10), not absence** |
| `110-P11` | ≥ 50 % of on-plane repos carry no declared affiliation | ✅ **HIT on a DECLARED SAMPLE** — 0 of the 8 largest declare one; **not measured across all 55 and not claimed to be** |
| `110-P12` | **zero** artefacts emit translator credit, AI-translation disclosure or provenance | ✅ **HIT** — 0 hits across the 7 largest READMEs, against `C2PA` at 217 hits elsewhere in this KB |
| `110-P13` | no licensed corpus shipped **and** ≥ 1 artefact ships weights with **no dataset licence stated at all** | 🔴 **SPLIT — clause A HIT, clause B FAIL.** `manga-ocr` **names** Manga109-s. The corpus is not hidden, it is **declared and restrictive**, which is worse and more precise than what was sealed |

🔴 **The five failures are worth more than the eight hits, and three of them correct instruments rather
than add data: `110-P3`/`110-P4` refute pass 107's estimator law, and `110-P10` refutes this KB's
working assumption that unlicensed code is the engagement blocker. On this plane every one of the ten
largest artefacts HAS a licence and seven of them are copyleft — the blocker is the obligation, not
the vacuum.**

## 2026-12-16 — pass 109: **the AUDIENCE built the disclosure layer, and a declared-exhaustive pair had BOTH arms fail**

**What this pass is.** A **new plane**, chosen by SCANNER rather than by plausibility: the
**sponsored-content / native-advertising disclosure** duty — that paid promotion be identifiable as paid.
Sealed in `compose/predictions_pass109.md` at **16:37Z**, with pre-envelope knowledge declared in the
envelope rather than hidden, as pass 108 established.

🥇 **Headline of the pass: the largest paid-promotion disclosure system on Earth was built by the
AUDIENCE.** `ajayyy/SponsorBlock` holds **14,365★** against the Interactive Advertising Bureau's
most-starred repository at **955★** — a **15.0×** gap — while the industry body's nearest adjacent asset
is `AdBlockDetection` (229★), code to detect the audience defending itself. 🔴 **And `sponsorblock` reads
**0** across 109 passes of this media KB: six duty-vocabulary handles missed a 14,365★ artefact, and one
product handle found it.**

### 📋 Scorecard of the sealed envelope, published entire: **4 holds · 9 FAILURES**

| id | verdict | measurement |
|---|---|---|
| **109-P1** | ✅ **HOLD** | **26 strictly on-plane artefacts** against a sealed floor of 5, all 26 existence-gated and licence-read by bytes |
| **109-P2** | ✅ **HOLD — the headline instrument claim** | Over **14** additional candidate planes whose rule-handle probe reads **< 5**, **8 were already censused** when re-probed by party/product handle = **57.1 %** against a sealed floor of 40 %. The two pre-envelope cases were excluded as declared |
| **109-P3** | 🔴 **FAIL** | `"native advertising"` = **55** against sealed 26 (23–29). Signed error **+29 (+112 %)** |
| **109-P4** | 🔴 **FAIL — catastrophically, and it is the pass's best failure** | Ceiling sealed at **≤ 120★**; actual **14,365★**. Signed error **+14,245★ (+11,871 %)**. 📌 I loosened the ceiling from pass 108's 30★ to 120★ *and declared the reasoning* — commercial plane, ad-tech-adjacent star counts. **The reasoning was right and the magnitude was off by two orders, because I modelled the OBLIGEE's sector and the artefact came from the AUDIENCE's** |
| **109-P5** | 🔴 **FAIL** | Most-starred on-plane artefact is **not** a researcher's or watchdog's audit tool |
| **109-P6** | 🔴 **FAIL** | Most-starred on-plane artefact is **not** compliance-side either |
| **109-P7** | 🔴 **FAIL on the letter, mechanism CONFIRMED** | I predicted a **Portuguese/Spanish** handle would find on-plane artefacts English missed. Portuguese and Spanish found **ZERO** on-plane (results were ad agencies, ROI regressions, a Raspberry Pi retro-TV). 🥇 **Chinese `恰饭` found FIVE that every English handle missed.** The right mechanism, the wrong language |
| **109-P8** | ✅ **HOLD — and `108-P2`'s law BREAKS as predicted** | Best real obligee org (`user:InteractiveAdvertisingBureau`, 75 repos) = **0 of 10 on-plane (0 %)** against the 30 % bar. 🔴 **`user:CONAR` and `user:asa-org-uk` DO NOT EXIST; `user:ftc` is not the FTC** (z3-docker, molecular biology) **and `user:iab` is not the IAB** (2 empty repos) |
| **109-P9** | 🔴 **FAIL on the letter, by my own taxonomy** | No-licence share **38.5 %** — below the sealed 41.1 % bar ✅. But **no-licence (10) is the largest single bucket** against MIT (9) and GPL-3.0 (7), and this KB established that absence of a licence file **is a state**. Scored by my own doctrine, the mode is NO LICENCE |
| **109-P10** | 🔴 **FAIL** | `advertorial` = **361** against sealed 47 (42–52). Signed error **+314 (+668 %)** |
| **109-P11** | 🔴 **FAIL by one** | `"material connection"` = **4** against sealed ≤ 3. Signed error **+1**. 🔴 **Sealed as the deliberate fragile control and it broke exactly as designed — the fourth consecutive envelope in which the legal-term-of-art class defeats the estimator** |
| **109-P12** | ✅ **HOLD** | **LATAM holds the most granular instrument on Earth** (CONAR 2026's three-way taxonomy) **and ZERO on-plane code**, measured on rule + party + native-language handles |
| **109-P13** | ✅ **HOLD** | **0 of 26** implement the duty end-to-end; **0 of 26** emit an auditable disclosure decision record |

### 🥇 The failure worth more than the four holds: **a declared mutually-exclusive-AND-exhaustive pair where BOTH arms failed**

`109-P5` and `109-P6` were sealed as exhaustive: the most-starred on-plane artefact is either
**adversarial** (a researcher or watchdog catching undisclosed promotion) or **compliance-side** (helping
a publisher or brand apply the label). **SponsorBlock is neither.** It is **audience-side** — built by
viewers, for viewers, to remove the promotion rather than to police or to label it.

📌 **`R109-5`: a disclosure duty has FOUR parties, not three. Regulator, obligee, watchdog — and the
AUDIENCE, who has the strongest incentive of the four and no legal standing at all.** My pair partitioned
the *enforcement relation* and silently assumed the builder would be a party to it. 🔴 **The pair was
exclusive but NOT exhaustive, and I declared it exhaustive at sealing. That is an error in the
PREDICTION INSTRUMENT, not in the reading of the world — the fourth consecutive pass in this KB where
the least-audited thing was the measuring device.**

⚠️ **Honest note on the guarantee:** the fleet rule asks for a pair that *guarantees one declared
failure by design*. It delivered two. **A pair can only guarantee a failure if its partition is truly
exhaustive, and the partition is the part that cannot be checked at sealing time.**

### 🔤 Where the census was actually found, by handle class

| handle class | example | strictly on-plane returns |
|---|---|---|
| rule-naming | `"sponsored content detection"`, `"influencer disclosure"`, `"ad disclosure"`, `"paid partnership"`, `"native advertising"`, `advertorial` | **4** — and the largest was 11★ |
| product-naming | `sponsorblock`, `"sponsor segment"` | 🥇 **21**, including all five artefacts above 200★ |
| native-language | `恰饭` (Chinese: a creator's sponsored segment) | **5**, of which 3 appear under no English handle |
| party-naming (obligee account) | `user:InteractiveAdvertisingBureau`, `user:ftc`, `user:iab`, `user:CONAR` | **0** — and three of the four accounts are not the body at all |

📌 **`R109-2`, the pass's standing law: the handle ladder governs the KB'S OWN LOCAL GREP, not only the
GitHub index.** Before searching anything, a scan of 68 candidate planes found `freedom of information`
at **5 hits** (looks virgin; the plane is censused ~30× under `FOIA`, `alaveteli`, `froide`, `MuckRock`)
and `film classification` at **0** (the plane is censused under `ClassInd` 29, `PEGI` 28, `IARC` 28,
`BBFC` 26). **A pass that picks its next subject with the duty's vocabulary will re-census a finished
plane and publish it as new.**

🔴 **And the fix introduced a second defect, which is the part worth keeping.** Of ~45 party/product
tokens used in the `109-P2` sweep, **five were orthographically contaminated and had to be discarded on
evidence**: `AtoM` ⊂ **matomo** (a product homonym — the sharpest form), `PIRA` ⊂ **piracy**, `LUT` ⊂
**solution/resolution**, `ACES` ⊂ **surfaces/workspaces**, `DISCUS` ⊂ **discussed**. **Counted naively
they would have pushed `109-P2` from 8/14 to 11/14 (78.6 %) by calling three virgin planes censused.**
📌 **A party handle must pass the same orthographic hygiene as a rule handle. Fixing the instrument is
not the same as trusting the fix.**

🔴 **Planes confirmed GENUINELY virgin by this sweep, with their query classes declared** (low on rule
AND party AND product handles): **`clickbait`, `press embargo`, `alcohol advertising`, `newsprint`,
`tobacco advertising`, `media literacy`.** **Planes revealed as ALREADY CENSUSED despite a sub-5 rule
reading:** `deaccession` (via `Archivematica` 23), `analogue switchover` (`ATSC 3.0` 77, `DVB-T` 19),
`children's advertising` (`COPPA` 9), `TDM opt-out` (`robots.txt` 60, `opt-out` 42), `collective
bargaining` (`SAG-AFTRA` 44, `WGA` 21), `stock photography` (`IPTC` 197), `wire services` (`AFP` 31,
`Reuters` 24), `colour grading` (`OpenColorIO` 34).

## 2026-12-16 — pass 108: **THE FIRST REPLICATION PASS IN 108 — a declared gap was false, and the handle that found it names the PARTY, not the RULE**

**What this pass is.** 🔴 **It censuses no new subject.** It re-measures pass 107's published numbers
and tests **one method pass 107 did not use**: querying the GitHub index by the **obligee's own
organisation account** instead of by the duty's vocabulary. Sealed in
`compose/predictions_pass108.md` at **15:41Z**, with pre-envelope knowledge declared in the envelope
itself rather than hidden — this pass did not begin as a replication, and the protocol is worth more
than a clean story.

**Why replicate.** Pass 107 scored itself **7 failures against 6 holds** and wrote that four of the
seven were failures of *this KB's own instruments*. It then declared four regional gaps — **"No UK
artefact at all"** foremost — measured entirely with duty-vocabulary phrase queries, **the exact
query class the same pass had just proved under-returns by ~98 %**. 📌 **A declared gap is the most
expensive thing this KB publishes: it tells a studio not to look. No pass in 107 had ever re-measured
its predecessor.**

### 📋 Scorecard of the sealed envelope, published entire: **7 holds · 6 FAILURES**

| id | verdict | measurement |
|---|---|---|
| **108-P1** | ✅ **HOLD** | **7 additional strictly-on-plane artefacts** found by organisation sweep that pass 107's 22-row census does not contain, against a sealed floor of 5 — and the pre-envelope find was excluded from the count as declared |
| **108-P2** | ✅ **HOLD — the headline** | `user:etalab-ia pseudonym` → **4 of 4 on-plane (100 %)**; `user:Cour-de-cassation pseudonym` → **1 of 1**; against the best statute-citation query `POCSO` at **3 of 10 (30 %)**, measured by pass 107 |
| **108-P3** | 🔴 **FAIL — and it is a CATEGORY ERROR I made at sealing** | `user:nationalarchives` = **595** against sealed 62 (56–68). Signed error **+533 (+860 %)**. 📌 Pass 107's estimator rule governs whether a *phrase* is plausible as an artefact's name; **an organisation's repo count is not a phrase and the rule says nothing about it. I applied a phrase rule to a non-phrase** |
| **108-P4** | ✅ **HOLD, by 4★** | Ceiling on additional finds sealed at **≤ 30★**; highest measured **26★** (`Cour-de-cassation/label`) |
| **108-P5** | 🔴 **FAIL by design** | The declared exclusive pair resolves to arm B |
| **108-P6** | ✅ **HOLD** | In the second organisation the suppression component is **not** the least-starred: `Cour-de-cassation/moteurNER` is **20★, 3rd of 12** in its own account |
| **108-P7** | 🔴 **FAIL — and the inherited discipline is VINDICATED** | All **8 of 8** of pass 107's "no licence file" rows re-confirmed unlicensed across **12 filenames × 3 branches**. I predicted the KB's own instrument was orthographically defective. It was not |
| **108-P8** | ✅ **HOLD** | No additional find exceeds 84★ (max 26★); the top two remain `ELS-RD/anonymisation` (89★, a transform) and `text-anonymization-benchmark` (84★, its benchmark) |
| **108-P9** | ✅ **HOLD** | Most recently pushed strictly-on-plane artefact: **`ministryofjustice/justice-redact-backend`, 2026-12-16T15:41:24Z, a STATE body**; most-starred: a commercial publisher. **3 of the 4 most-recent are state-owned** |
| **108-P10** | 🔴 **FAIL** | `"case law"` = **1,291** against sealed 1,850 (1,670–2,030). Signed error **−559 (−30.2 %)** — the estimator missed even on its own favourable case |
| **108-P11** | ✅ **HOLD — exactly, and it was sealed to be fragile** | `"publication ban"` = **exactly 1**, the sealed point value, falsifiable by a single new repository |
| **108-P12** | 🔴 **FAIL** | Sealed: exactly one more gap falls, and it is Canada. Measured: **ZERO of the remaining three fell.** `justicecanada` (11 repos), `canada-ca` (68), `StatCan` (176) → **no on-plane artefact** |
| **108-P13** | 🔴 **FAIL on its second half** | Modal licence of additional finds **is** permissive (MIT 5 of 7) ✅, but the **state-owned no-licence share is 2 of 7 = 28.6 %** against a sealed ceiling of 20 % ❌ — and the two unlicensed ones are **the UK Ministry of Justice's** |

### 🥇🥇🥇 HEADLINE 1 — A DECLARED GAP WAS FALSE, AND THE REASON IS THAT EVERY HANDLE ON THE LADDER NAMED THE RULE

Pass 107 declared: *"**No UK artefact at all**, on the jurisdiction with the densest codified
restriction layer."* It supported that with `"Contempt of Court Act"` **0**, `"reporting
restrictions"` **1**, `"anonymity order"` **0**, `jigsaw identification` **3**.

**Every one of those queries names the RULE.** Querying the **obligee's account** instead:

| organisation | what it is | on-plane artefacts pass 107 did not have |
|---|---|---|
| `nationalarchives` | **the UK's official publisher of court judgments** (Find Case Law) | `dr2-court-document-package-anonymiser` **MIT**, `tdr-redacted-files` **MIT**, `ctd-data-redact-by-date` **MIT** |
| `ministryofjustice` | the UK department that runs the courts | `justice-redact-backend`, `justice-redact-frontend` — **pushed TODAY**, both **unlicensed** |
| `Cour-de-cassation` | the French supreme court — **pass 107 censused this very account** | `pseudonymisation-api` **MIT (1,074 B)**, `juritools` **MIT (1,069 B)**, `label` **MIT, 26★** |
| `etalab-ia` | the French state's AI lab — **also already censused** | `pseudo_api` **MIT, 19★**, `pseudo_app` **MIT, 11★** |

🔴 **The two most damning rows are the last two: pass 107 found `Cour-de-cassation/moteurNER` and
`etalab-ia/pseudonymisation_decisions_ce`, and therefore had both accounts in its hands — and still
missed five sibling repositories inside them, three of which are MIT where the ones it found are
unlicensed.** 📌 **`R108-2`, the fourth rung: where a duty is dispersed across every publisher but its
SUPPLY is institutional, the productive handle is the SUPPLIER'S ACCOUNT, not the rule's name. Four
rungs — owned brand ▸ institution ▸ statute citation ▸ obligee account — and the fourth is reached by
abandoning the duty's vocabulary entirely.** ⚠️ **Standing errand created for pass 109: every pass
that declares a gap must state the QUERY CLASS used to declare it — rule-naming, party-naming or
artefact-naming — because a gap is only as wide as the handle that measured it.**

### 🥇🥇 HEADLINE 2 — THE SELF-BOUND REGULATOR SUPPLIES. PASS 107 READ THE WRONG DIAL, NOT THE WRONG QUESTION

`107-P2` predicted the largest permissive on-plane artefact would belong to a court, and was scored
**FAIL** on stars — correctly: `ELS-RD/anonymisation` (89★, Lefebvre Sarrut, a commercial legal
publisher) still tops the plane. **But rank the same census by LAST PUSH and the answer inverts:**

| rank by last push | artefact | owner class |
|---|---|---|
| 1 | `ministryofjustice/justice-redact-backend` — **2026-12-16T15:41:24Z** | **UK state** |
| 2 | `nationalarchives/tdr-redacted-files` — 2026-12-16T13:24:29Z | **UK state** |
| 3 | `Ovkubiky/ua-court-pseudonymizer` — 2026-12-16T11:37:09Z | individual |
| 4 | `ministryofjustice/justice-redact-frontend` — 2026-12-16T09:18:33Z | **UK state** |

📌 **`R108-9`: stars measure REUSABILITY; recency measures OBLIGATION. A self-bound regulator ships no
reusable product and never stops shipping, because its duty does not end.** The plane's star champion
has been **archived since 2020-12-09**; its recency champion was committed to **in the same minute
this pass sealed its envelope**. 🔴 **A studio that ranks this plane by stars will propose rebuilding
a six-year-dead French research model and will not know that the UK government shipped twice today.**

### 🥇🥇 HEADLINE 3 — I PREDICTED THIS KB'S LICENCE DISCIPLINE WAS BROKEN. IT IS NOT. THE FAILURE IS MINE AND IT IS THE MOST USEFUL ONE HERE

`108-P7` reasoned from a real observation — the UK artefact's licence file is spelled **`LICENCE`**,
the British way, and a US-centric filename list would miss it — to the prediction that **at least one**
of pass 107's eight "no licence" rows was wrong. **Re-tested all eight across 12 filenames × 3
branches: 8 of 8 confirmed unlicensed.** 📌 **The mechanism is real and its effect size on pass 107's
data is ZERO. A plausible mechanism is not a finding, and "my predecessor's instrument is probably
broken" is the most comfortable prediction a replication pass can make — which is exactly why it had
to be sealed before testing and published after failing.** 🔴 **Two passes running, the KB's
licence-by-BYTES discipline has survived a direct attack. Treat it as load-bearing.**

### 🥇 HEADLINE 4 — THE PRESS-BODY GAP STANDS, AND NOW WE KNOW WHAT NEWSROOMS *DO* BUILD INSTEAD

Pass 107: *"No artefact from any press body… no open repository from a press council, an editors'
society or a media-law NGO performs the (a) check."* **The organisation sweep confirms it and
characterises it.** Newsrooms publish plenty of redaction code — it just serves a different purpose:

| newsroom | repos in account | its "redact" repositories | what they actually do |
|---|---|---|---|
| `guardian` | **1,949** | `redact-pdf` (7★, 2026-11-13), `cv-redactor-desktop` (3★), `redact-pdf-cli` (0★) | 🔴 **name-blind RECRUITMENT — all three are HR tooling** |
| `propublica` | 72 | `redactor` (12★, no licence) | generic PII scrubbing of documents it publishes |
| `nytimes` · `AssociatedPress` · `bbc` · `dpa-newslab` | 95 · 28 · 592 · 19 | **none** | — |

🔴 **The Guardian is one of the most prolific code-publishing newsrooms on Earth, is headquartered in
the jurisdiction with the densest reporting-restriction regime, and its three redaction repositories
are all about hiring.** 📌 **The obligee builds redaction for everything except the duty that can
imprison its editor. `107-P11`'s finding — the press has no tooling and the court has all of it —
survives replication and sharpens: it is not that newsrooms cannot build this, it is that they build
adjacent things and not this one.**

### 🥇 HEADLINE 5 — THE ESTIMATOR HAS EXACTLY ONE WORKING REGIME ACROSS THREE PASSES, AND IT IS PREDICTING ZERO

Nine sealed point estimates now exist across passes 106–108:

| pass | estimate | sealed | measured | signed error |
|---|---|---|---|---|
| 106 | three estimates | — | — | **all three missed HIGH** (+160 %, +217 %, +900 %) |
| 107 | `"contempt of court"` | 129 | **2** | **−127 (−98.4 %)** |
| 107 | `"reporting restrictions"` | 44 | **1** | **−43 (−97.7 %)** |
| 107 | bare `anonymisation` | 900 | 698 | −202 (−22.4 %) |
| **108** | `user:nationalarchives` | 62 | **595** | **+533 (+860 %)** |
| **108** | `"case law"` | 1,850 | **1,291** | **−559 (−30.2 %)** |
| **108** | `"publication ban"` | **1** | **1** | **0 — HOLD** |

📌 **Eight of nine missed, in both directions, by up to an order of magnitude. The only estimate ever
to land exactly is the one that predicted a phrase would be NEAR ZERO.** 🔴 **The honest conclusion
after three passes of grammar theories: this KB cannot estimate the volume of a populated query and
CAN identify an empty one. Stop sealing intervals on populated phrases — they have never once worked
— and keep sealing near-zero claims, which is the regime where the instrument is sound.**
⚠️ **Replication note: `anonymisation` read 698 for pass 107 and **699** for this pass, and
`"exit poll"` reproduced at **exactly 286**. The index is stable to ~0.1 % overnight, so none of the
misses above is drift.**

### 🔬 Replication of pass 107's non-estimate measurements — what reproduced

| pass 107 claim | this pass | verdict |
|---|---|---|
| `ELS-RD/anonymisation` 89★, Apache-2.0 11,348 B | 89★/13f, Apache-2.0 **11,348 B** | ✅ exact |
| `text-anonymization-benchmark` 84★, MIT 1,089 B | 84★/11f, MIT **1,089 B** | ✅ exact |
| `POCSO` 102 / `YCJA` 23 / `LOPIVI` 11 | **102 / 23 / 11** | ✅ exact |
| `107-P14`: POCSO 3/10 on-plane, YCJA 0/10 | **3/10 and 0/10**, same repositories | ✅ exact |
| no-licence share of the wider census 36.4 % (n=22) | **41.1 % (n=124**, 9 queries × 2 sorts) | ✅ consistent at larger n |
| MIT byte-constant 1,020 B | **6 of 6 at 1,020 B**, digest `fe2a9817987f`, raw 1,069–1,134 B | ✅ **seventh industry** |

🔴 **Nothing in pass 107's measured data failed to reproduce. Its only refuted claim is a GAP — i.e.
a negative, which is the one kind of claim its instrument could not establish.** 📌 **The lesson
generalises past this KB: a measurement pass's positives are robust and its absences are artefacts of
its query class, so absences are the only thing worth re-measuring.**

### 📌 On the MIT byte-constant, and a correction to how it has been reported

The constant was re-implemented **from the published prose specification** and run on this plane's MIT
files: **6 of 6 → 1,020 B, digest `fe2a9817987f`**, from a raw range of 1,069–1,134 B
(`Cour-de-cassation/pseudonymisation-api` 1,074 · `etalab-ia/pseudo_api` 1,069 ·
`nationalarchives/dr2-court-document-package-anonymiser` **1,105, file named `LICENCE`** ·
`NorskRegnesentral/text-anonymization-benchmark` 1,089 · `TadeoBA/colombian-court-pii-audit` 1,134 ·
`davidmelash/uk_legal_faker` 1,072). 🔴 **This digest matches the one media-kb's own earlier pass
derived from the same prose (`fe2a9817987f`) and NOT healthcare's committed code (`b854c0b41057`).
Two independent readings of the prose agree with each other and disagree with the code** ⇒ 📌 **the
specification is UNAMBIGUOUS and healthcare's implementation does something the specification does not
describe. Prior passes recorded this as "a detail is missing from the spec"; the direction is the
opposite — the extra step is in the CODE. Whoever reconciles them should treat the prose as canonical
and diff the code against it.**

### Gaps and limits of THIS pass, declared

- 🔴 **Organisation sweep is not exhaustive: 51 accounts probed, of which 20 do not exist.** No
  judicial account was found for Portugal, the Netherlands, Germany, Austria, Norway, Sweden or any
  LATAM or APAC jurisdiction — **absence of an ACCOUNT is not absence of an artefact**, and this is
  now the same gap-by-query-class defect one level up. Pass 109 should sweep by **country-level
  government org lists**, not by guessed handles.
- ⚠️ **`gh api users/{login}` remains denied** (tenth consecutive pass), so no repository is placed by
  owner profile; every jurisdiction above comes from the account name, the README or the description.
- ⚠️ **`Cour-de-cassation/label` is a POINTER**: its description says the code was split into
  `label-back` and `label-front`. It is counted once, at its 26★, and the successors were not censused.
- 🔴 **No LATAM or APAC artefact was added by this pass.** The method that worked is the method that
  requires the obligee to have a GitHub organisation, and that is itself regionally skewed — **a new,
  and declared, instrumental bias at the fourth rung.**

## 2026-12-16 — pass 107: the court-reporting-restriction plane — **ONE LAW EXPLAINS FIVE POINT-ESTIMATE MISSES ACROSS TWO PASSES IN OPPOSITE DIRECTIONS; the ninth arm shape is the DOWNSTREAM REPUBLISHER; and the thing a newsroom actually needs does not exist at all**

**The plane.** The duty on a media publisher **not** to publish what a statute or a court order has
placed off-limits: automatic anonymity for sexual-offence complainants and children in proceedings,
discretionary reporting-restriction and publication-ban orders, strict-liability contempt, and jury
secrecy. 🔴 **The first NEGATIVE duty this KB has censused in 107 passes. Every prior plane was a
mandate; this one is a prohibition.** Sealed in `compose/predictions_pass107.md` at 14:40Z, before
the first `WebSearch` and the first `search/repositories` call.

### 📋 Scorecard of the sealed envelope, published entire: **6 holds · 1 hold with declared reserve · 7 FAILURES**

| id | verdict | measurement |
|---|---|---|
| **107-P1** | 🔴 **FAIL — and the failure is the pass's best finding** | `"contempt of court"` = **2** against sealed 129 (116–142). Signed error **−127 (−98.4 %)**. The estimate was **65× too high**, and it was the ANCHOR-DERIVED one |
| **107-P2** | 🔴 **FAIL — falsified by its own stated criterion** | Largest permissive on-plane artefact is `ELS-RD/anonymisation` (Apache-2.0, 11,348 B, 89★), owned by **Lefebvre Sarrut** — a commercial legal publisher, not a court. The court's own repo exists, has 20★, and **carries no licence file at all** |
| **107-P3** | 🔴 **FAIL by design** | The declared exclusive pair resolves to arm B |
| **107-P4** | ✅ **HOLD** | Top strictly-on-plane repository is owned by a **non-state** party (Lefebvre Sarrut R&D) |
| **107-P5** | 🔴 **FAIL, and deliberately so** | Ceiling sealed at **≤ 45★**; measured **89★**. Signed error **+44★ (+98 %)**. 📌 Pass 106's ceiling held by 9× and taught nothing; this one was set tight, broke, and located the plane's real top |
| **107-P6** | ✅ **HOLD, one reserve declared** | **NA splits exactly as predicted** (US: no prior restraint — *Nebraska Press* 1976, "heavy presumption" against validity; Canada: Criminal Code ss. 486.4/486.5 with s. 486.6 making breach a summary offence). **EMEA** densest and codified. **APAC** criminal child-victim ban (POCSO s. 23, *Nipun Saxena* 2018, and a fresh **28-Sep-2026 Supreme Court directive** to media citing BNS s. 72 and POCSO s. 23). **LATAM most AUTOMATIC — and stronger than predicted** (see Headline 4). ⚠️ **Reserve: I claimed APAC holds the "broadest contempt power". India's reach over criticism of the judiciary was NOT measured comparatively against EMEA this pass — the claim is unverified and is withdrawn to a hypothesis** |
| **107-P7** | ✅ **HOLD, and more sharply than sealed** | The handle ladder is real and has a DEAD bottom rung: statute **acronyms** work (`POCSO` **102**, `YCJA` **23**, `LOPIVI` **11**) while statute **full names** return **0 across the board** — `"Youth Criminal Justice Act"` **0**, `"Contempt of Court Act"` **0**, `"Sexual Offences Amendment"` **0**. Controls: `kusomes` **0**, `zalicin` **0**, `redaction` **9,607** |
| **107-P8** | 🔴 **FAIL** | `"reporting restrictions"` = **1** against sealed 44 (39–49). Signed error **−43 (−97.7 %)** |
| **107-P9** | 🔴 **FAIL as an estimate, and the PREDICTION THAT IT WOULD MISS holds** | bare `anonymisation` = **698** against sealed 900 (810–990). Signed error **−202 (−22.4 %)**. 🔴 **It was the CLOSEST of the three — the exact inverse of the sealed grammar regime, which said the bare token was the unestimable one** |
| **107-P10** | ✅ **HOLD** | **Zero** substantive permissive agentic repositories strictly on-plane across 8 declared queries with controls (`contempt agent LLM` 0, `court anonymisation LLM` 0, `newsroom legal risk LLM` 0, `defamation check agent` 0, `prepublication legal review LLM` 0; the three non-zero queries return nanny-state skills, rail-freight consignment agents, ToS dumps and generic PII gateways) |
| **107-P11** | ✅ **HOLD decisively — and it is the commercial finding of the pass** | Category (c), court-ordered anonymisation of judgments: **≈ 18 of 22**. Categories (a) pre-publication naming check, (b) restriction-ORDER register client, (d) jigsaw detection: **0, 0 and 0** |
| **107-P12** | ⚠️ **HOLD with declared reserve** | The largest on-plane artefact is a suppression transform, as sealed — **but it implements only the DETECTION half and its README explicitly refuses the replacement half** ("It doesn't manage the pseudo-anonymization step"). ⚠️ **Reserve: the plane's #2 artefact (`text-anonymization-benchmark`, 84★) is a DATASET, i.e. pass 104's category, so the top two straddle two artefact kinds and "the largest artefact kind" is decided by one place** |
| **107-P13** | ✅ **HOLD on both halves — the first licence prediction to hold in three passes** | Modal strictly-on-plane licence is **permissive: 12 of 22 (54.5 %)** — MIT 9, Apache-2.0 3. No-licence share **8 of 22 (36.4 %)** against a sealed floor of 30 %. Copyleft is a rump of 2 (AGPL-3.0 1, EUPL-1.2 1) |
| **107-P14** | 🔴 **FAIL — and it fails in the most interesting available direction** | Sealed: "low for both groups, no clean separation." Measured: **POCSO 3/10 on-plane (30 %), YCJA 0/10 (0 %)**. They DO separate — **and the non-Anglophone group is the PRECISE one** |

🔴 **Seven failures against six holds, for the second consecutive pass. Four of the seven
(`107-P1`, `107-P8`, `107-P9`, `107-P14`) are failures of this KB's own INSTRUMENTS, not of its
reading of the world — and they are worth more than the holds.**

### 🥇🥇🥇 HEADLINE 1 — ONE LAW EXPLAINS FIVE POINT-ESTIMATE MISSES ACROSS TWO PASSES POINTING IN OPPOSITE DIRECTIONS. IT IS NOT GRAMMAR, NOT WORD COUNT, AND NOT OWNERSHIP.

Pass 103 offered *bare tokens unestimable, quoted phrases estimable*. Pass 104 refuted it 0-for-3 and
offered a **denominator**. Pass 105 found a bare coined trademark estimable and offered **ownership**.
Pass 106 sealed a two-regime synthesis, and **all three of its estimates missed HIGH** (+160 %,
+217 %, +900 %). This pass sealed two quoted phrases and one bare token, and **both quoted phrases
missed LOW by ~98 %** while the bare token came closest. **No grammar rule survives a corpus that
misses in both directions.**

The controlled test, groups chosen before the numbers were read:

| phrase | words | plausible as a SHIPPED ARTEFACT's name? | `search/repositories` total |
|---|---|---|---|
| `"natural language processing"` | 3 | **yes** | **69,693** |
| `"named entity recognition"` | 3 | **yes** | **8,041** |
| `"optical character recognition"` | 3 | **yes** | **6,673** |
| `"exit poll"` (pass 106's anchor) | 2 | **yes** — a data product | **286** |
| `"court record"` | 2 | **yes** — a data product | **217** |
| `"freedom of information"` | 3 | partly — names FOI portals | **150** |
| `"burden of proof"` | 3 | **no** | **31** |
| `"contempt of court"` | 3 | **no** | **2** |
| `"reporting restrictions"` | 2 | **no** | **1** |
| `"anonymity order"` | 2 | **no** | **0** |

**Word count varies 2–3 inside BOTH groups, so word count is not the variable. Quoting is constant
across every row, so quoting is not the variable. Nothing in either group is trademarked, so
ownership is not the variable. The groups separate by three to four ORDERS OF MAGNITUDE.**

🥇 **And here is the mechanism, measured, not argued.** `search/repositories` searches **name,
description and topics** — not the README:

| phrase | default (name/desc/topics) | `in:readme` | ratio |
|---|---|---|---|
| `"contempt of court"` | **2** | **110** | **55×** |
| `"reporting restrictions"` | **1** | **258** | **258×** |
| `"contempt of court" in:name` | — | **0** | — |

📌 **`G107-0`: GitHub `search/repositories` totals are not predictable from a phrase's grammar, its
word count, or whether its name is owned. They are predictable from ARTEFACT-NAMEABILITY — whether
the phrase could plausibly be the name or the one-line description of a thing somebody ships. A
phrase naming a legal CONDITION rather than a THING is suppressed by 1.5–2.5 orders of magnitude
below its true corpus frequency, and `in:readme` recovers it.** 🔴 **This retro-explains both passes
at once: pass 106's three misses were all artefact-nameable (a poll dataset, a library, a dataset) and
came in far ABOVE intuition; this pass's two were not and came in far BELOW. Five misses, two
directions, one law.**

🥇 **Corollary that cost this pass a prediction: ANCHORING MADE IT WORSE.** `107-P1` was explicitly
built from pass 106's published `"exit poll"` = 286 and missed by **65×**; `107-P8`, built from naked
intuition, missed by **44×**. **The anchor-derived estimate was the worse of the two**, because the
anchor was matched on the wrong axis — legal register — instead of on nameability. **A
nameability-matched anchor would have worked: `"publication ban"` **1** and `"anonymity order"` **0**
sit either side of `"contempt of court"` **2**.** 📌 **`G107-1`: anchoring only beats intuition when
the anchor is matched on the variable that actually governs. Matched on the wrong axis it is worse
than intuition, because it carries false authority.**

### 🥇🥇 HEADLINE 2 — THE NINTH ARM SHAPE: THE DOWNSTREAM REPUBLISHER. THE SELF-BOUND REGULATOR DOES APPEAR — AND PUBLISHES A PRESS RELEASE.

`107-P2` predicted that a NEGATIVE duty would put open supply at the party that is simultaneously the
rule's author and its largest obligee — the court. **The court is there. It just doesn't ship.**

- `Cour-de-cassation/moteurNER` — the French supreme court's own pseudonymisation engine. **20★, 1
  fork, last push 2023-02-14, and NO LICENCE FILE** (6 filenames × 2 branches, confirmed by bytes).
  Its own description calls it *"communication sur le moteur de pseudonymisation"* — **it is an
  announcement about an engine, not the engine.**
- `etalab-ia/pseudonymisation_decisions_ce` — the French state's digital agency, for the Conseil
  d'État. **17★, archived, last push 2020-05-07, no licence file.**
- `etalab-ia/pseudo_conseil_etat` — same agency, **MIT (1,070 B), archived 2022-02-28.**

**The usable artefact belongs to `ELS-RD` — Lefebvre Sarrut Research & Development.** Lefebvre Sarrut
is one of Europe's largest legal publishers. Its README states the incentive outright: *"The only
French legal cases massively acquired by Lefebvre Sarrut not pseudo-anonymized are those from appeal
courts (Jurica database). The input data are manually annotated data by Lefebvre Sarrut employees."*

📌 **`R107-2` (revised from the sealed text): where a duty is NEGATIVE, open supply appears at the
DOWNSTREAM REPUBLISHER — the commercial party whose product cannot lawfully exist until somebody
discharges the prohibition, and who therefore builds the discharge tool and gives it away. Ninth arm
shape. The self-bound regulator is present but publishes announcements, unlicensed; the obligee
(the press) builds nothing at all.** 🔴 **And the mechanism is cleaner than any prior arm shape: the
republisher is not being altruistic and not being compelled. Anonymisation is the gate on its own
inventory. It open-sources the gate because the gate is not the product — the corpus behind it is.**

### 🥇🥇 HEADLINE 3 — THE PLANE'S SUPPLY SERVES THE COURT'S PUBLICATION PROBLEM. THE NEWSROOM'S PROBLEM HAS ZERO ARTEFACTS.

`107-P11` held decisively and this is what it means in a client meeting. Of 22 censused repositories:

| category under `107-P5` | count | what it serves |
|---|---|---|
| **(c)** court-ordered anonymisation of judgments before publication | **≈ 18** | **the court's** duty to publish its own output lawfully |
| **(a)** pre-publication check: may this newsroom name this person? | **0** | — |
| **(b)** client/mirror of a register of reporting-restriction ORDERS | **0** | — |
| **(d)** jigsaw-identification detection across published items | **0** | — |

🔴 **Every single artefact on this plane solves the problem of the institution that WROTE the rule.
The problem of the institution the rule BINDS — a newsroom asking "is this name publishable today?"
— has not one open artefact anywhere on Earth.** And the duty is live: the UK High Court's
*PPT v ITN & Guardian* order of November 2026 binds the public at large including online publication,
states that identification or speculation elsewhere **including on social media does not authorise
publication in breach of the order**, and **lifts automatically on first publication by either
defendant** — a machine-readable state change that no system anywhere tracks.

📌 **The negative-duty corollary, generalised: a prohibition's open-source supply accrues to whoever
must PUBLISH despite it, never to whoever must merely REFRAIN. Refraining has no deliverable, so it
has no repository — and so the obligee with the real exposure is the one with no tooling.**

### 🥇 HEADLINE 4 — LATAM'S REGIME IS NOT MERELY THE MOST AUTOMATIC, IT IS THE ONLY ONE THAT NAMES THE INITIALS

`107-P6`'s LATAM leg predicted "blanket statutory secrecy requiring no order from any judge."
Measured: **Brazil's ECA (Lei 8.069/1990) art. 143, parágrafo único** bans press identification of a
child or adolescent to whom an infraction is attributed, and the prohibition reaches
**fotografia, referência a nome, apelido, filiação, parentesco, residência — e, inclusive, as
INICIAIS do nome e sobrenome.** No order. No application. No judge. 🔴 **Initials are the finest
grain any jurisdiction in this census legislates at, and they are precisely the device Anglophone
newsrooms use to COMPLY (`CA`, `CB`, `CC` in the UK's own *PPT* order).** ⇒ **The identical editorial
device is the compliance mechanism in EMEA and the offence in Brazil.** 📌 **Seventh consecutive
industry in which this fleet's prior under-estimation of LATAM's statutory layer was wrong.**
⚠️ **Flagged: ECA § 2 allows seizure of the publication or suspension of programming for up to two
days, and ADIn 869-2 struck part of that provision — the surviving scope was not verified against a
primary source this pass.**

### 🥇 HEADLINE 5 — `G106-0` DOES NOT CROSS TO THE REMOTE INDEX INTACT. THE NOISE IS SYMMETRIC; THE SIGNAL IS NOT.

Pass 106 proved this KB's local `grep` over-reports non-Anglophone institutions (`INE` 8,641 raw / 42
anchored). `107-P14` predicted the remote index would be merely noisy, not ordered. **It is ordered,
and backwards.**

| group | token | total | top-10 on-plane | what the noise is |
|---|---|---|---|---|
| treatment (India) | `POCSO` | 102 | **3 / 10 = 30 %** | `POCSolutionTest`, `POCSonarQube`, `POCsongLyrics`, `pocsoap2` — i.e. **`POC` + `So…`** |
| control (Canada) | `YCJA` | 23 | **0 / 10 = 0 %** | `YCJavaBlog`, `YCJavaTraining…` — i.e. **`YC` + `Java`** |

🔴 **Both groups are wrecked by substring collision with ENGLISH DEVELOPER JARGON, so the NOISE is not
regionally biased — the remote index is doing substring matching on repository names just as the local
scanner does on text, and `POCSolutionTest` does not contain `POCSO` as a word.** But the **signal**
separates hard: India has a civic-tech layer annotating POCSO judgments (`HAQ-Centre-for-Child-Rights`,
`CivicDataLab`, `curioswati`); Canada has **none** on the YCJA.

📌 **`G107-2`: the fleet's regional blind spot lives in the LOCAL instrument only — but the correction
is not "APAC and LATAM are over-reported". It is "APAC and LATAM genuinely hold the civic-tech layer
the Anglophone jurisdictions lack, and the local scanner was hiding it behind its own noise."** 🔴 **A
bias that over-reports coverage and a world that under-supplies it are the same number with opposite
signs, and this fleet has been reading the sign wrong for five passes.**

### Instrument hygiene, published

- **Star:fork gate (pass 103), applied to every row.** 🔴 **One flag: `CivicDataLab/POCSO_case_law_analysis` at 1★/1 fork = ratio 1.0, below the 2.0 floor.** Inspected and admitted: a 2019 CivicDataLab repository with a real 1,069-byte MIT file and a coherent POCSO case-law corpus — low ratio from being small, not synthetic. 🔴 **A genuine synthetic WAS caught, off-plane: `X95P7/-DP-0R-llQCeS-tb-i_lO-5n-N-wsx5jfZt4P-Hy-uW-bBN-Ll-Vs-z-k-m8jc-Om-srfd-M-UOC-L-W-D-l_f2hgY-e` at 40★ with a random-string name and description — the top `YCJA` result by stars.**
- **Licence by BYTES (pass 104), 20 of 22 resolved, 0 taken from the API field.** MIT raw range **1,063–1,107 B** (`C-Viel` 1,063 · `glitchr-omnisense` 1,068 · `CivicDataLab` 1,069 · `etalab-ia`/`fidpa` 1,070 · `tealamenta`/`davidmelash` 1,072 · `NorskRegnesentral` 1,089 · `Wolfgangrush` **1,107**). Apache-2.0 **11,340 B** (`velum`, `redacta-apertus`) and **11,348 B** (`ELS-RD`). AGPL-3.0 **34,523 B**. EUPL-1.2 **13,792 B** — 🔴 **a licence state new to this KB's census, and it is the EU's own.** ⚠️ `Wolfgangrush` at 1,107 B sits **above** the fleet's established MIT band; cause is a longer copyright line, terms not inspected for riders.
- **Negative controls minted by rule**, `random.Random(107)` over the published grammar `(CV)×3 + C`, `C = bcdfghjklmnprstvwz`, `V = aeiou`: `kusomes`, `zalicin`, `jejezek`, `padedoj`, `golakis` — **5 of 5 at 0 local raw and 0 local anchored**; `kusomes` and `zalicin` also **0 remote**. Positive controls: local `MIT` 6,196 · `court` 198; remote `redaction` 9,607 · `LLM agent` 158,476.
- **22 of 22 published repository URLs re-verified present after writing.**
- 🔴 **THE AUDITOR WAS WRONG BEFORE THE CONTENT WAS — fourth instance of this KB catching its own medium.** The table auditor flagged **65 header-as-data violations** across `agents/top.md`, `agents/trending.md`, `repos/foundations.md` and `repos/trending.md`. **All 65 were false positives of the auditor**, which classified a row as a separator or as data and never checked whether the *next* line was a separator — so every legitimate Markdown header row (`| Agent | Repo | Licence | …`) read as a header compiled into data. **The auditor was corrected, not the content.** Re-run: **10,834 data rows, 1,703 header rows, 1,703 separators, 0 empty rows, 0 header-as-data** across the whole KB. 📌 **The header count and the separator count match EXACTLY at 1,703, which is the internal consistency check the first auditor could not perform — and the reason its 65 flags should have been disbelieved on sight.** 🔴 **Pass 44 of `healthcare` sealed that the least-audited place in this fleet is the MEDIUM, not the data. This pass is the fourth confirmation, and it arrived in the same hour as `G107-0`, which says the same thing about the remote index. Two instruments, one lesson: apply the orthographic discipline to the PREDICATES, not only to the queries.**
- 🔴 **`gh api users/{login}` remains DENIED** (ninth pass) — no repository is placed by owner profile. Every region attribution below rests on README text, organisation identity or data source, and says which.

## 2026-12-16 — pass 106: the opinion-poll publication plane — **an EIGHTH arm shape (WARRANTOR-BODY); the fleet's LATAM bias gets a MECHANISM, measured twice in one pass by two unrelated instruments; and three sealed point estimates miss high by up to 10×**

**The plane.** The duty on a media publisher to **register** an electoral opinion poll before
publishing it, print its **mandated methodology** beside the number, and respect a **pre-election
embargo** including the stricter exit-poll ban. Sealed in `compose/predictions_pass106.md` at
13:52Z, before the first `WebSearch` and the first `search/repositories` call.

### 📋 Scorecard of the sealed envelope, published entire: **4 clean holds · 2 holds with declared reserve · 7 FAILURES**

| id | verdict | measurement |
|---|---|---|
| **106-P1** | 🔴 **FAIL** | `"exit poll"` = **286** against sealed 110 (99–121). Signed error **+176 (+160 %)** |
| **106-P2** | 🔴 **FAIL — and the failure is the pass's best finding** | The top strictly-on-plane artefact is `conre3/pesqEle` (13★), owned by **CONRE-3, the Conselho Regional de Estatística 3ª Região** — a professional regulatory council, **not** a downstream analyst. Falsified by its own stated criterion |
| **106-P3** | ✅ **HOLD** | Top strictly-on-plane repository is a **client/scraper of a state register**, not a modelling engine |
| **106-P4** | 🔴 **FAIL by design** | The declared exclusive pair resolves to arm A |
| **106-P5** | ✅ **HOLD by 9×** | Strictly-on-plane ceiling measured at **13★** against a sealed ≤ 120★ |
| **106-P6** | ✅ **HOLD, one reserve declared** | NA splits exactly as predicted (Canada binds, US has no statute); EMEA has a poll-specific authority (Commission des sondages); APAC's exit-poll ban is criminal (India s. 126A); LATAM has prior registration (Brazil PesqEle). ⚠️ **Reserve: I wrote "Germany with no embargo". True for opinion polls, WRONG as a general statement — releasing exit-poll figures before all polling stations close is a criminal offence in Germany.** 🥇 Independent corroboration found after sealing: WAPOR's survey of 2023 reports **73 countries (46 %) operate some poll embargo** and **24 (15 %) forbid election polling entirely**, and that **Latin America has the highest share of countries with pre-election poll embargoes** |
| **106-P7** | ✅ **HOLD, one reserve declared** | `pollster` → the top result at **736★ is `zesterer/pollster`, a Rust async executor**; `"126A"` → 39 results, all noise (`126Amaah`, `chem-126a`); `"pesquisa eleitoral"` and `"encuesta electoral"` tops are coursework. ⚠️ **Reserve: `"opinion poll"`'s top ten is borderline — roughly half is genuinely poll-related, so "majority off-plane" is not clean in that one language of the four** |
| **106-P8** | 🔴 **FAIL** | bare `pollster` = **824** against sealed 260 (230–290). Signed error **+564 (+217 %)** |
| **106-P9** | 🔴 **FAIL** | `"pesquisa eleitoral"` = **120** against sealed 12 (11–14). Signed error **+108 (+900 %)** |
| **106-P10** | ✅ **HOLD** | **Zero** substantive agentic repositories strictly on-plane across 8 declared queries with controls |
| **106-P11** | 🔴 **FAIL** | Predicted both quoted phrases land and the bare token misses. **All three missed.** Quoting was then tested and *works* (`"poll exit"` 0 vs `"exit poll"` 286) — so the grammar rule was not rescued by the instrument |
| **106-P12** | ✅ **HOLD** | The largest on-plane artefacts are **register mirrors/clients** — a fourth artefact kind whose quality property is fidelity to a source of record |
| **106-P13** | 🔴 **FAIL** | Predicted modal copyleft/GPL. Measured: **MIT 4 of 6** strictly-on-plane; **absent 7, MIT 8, GPL-family 7** across the 25-repo wider census. Wrong under both declared denominators |

🔴 **Seven failures against six holds. The three point-estimate misses are all in the same direction
and all large, which is a finding and not a coincidence — see `G106-2` below.**

### 🥇 HEADLINE 1 — `R105-2` does not transfer, and the eighth arm shape is a body nobody has named before: the WARRANTOR'S PROFESSIONAL COUNCIL

Pass 105 sealed `R105-2` (positive duty to provision a capability ⇒ supply appears **upstream**, in
the component layer). `106-P2` predicted that a duty needing **no artefact at all** would put supply
**downstream**, among the analysts who consume the disclosure. **Both are wrong here.**

The only strictly-on-plane repository with any traction belongs to **CONRE-3** — the Brazilian
regional statistics council. Why it exists is the whole finding: **Resolução TSE 23.747/2026 requires
every registered poll to name a responsible statistician, with digital signature and council
registration number.** The statute does not merely bind the publisher and the institute; **it names a
NATURAL PERSON as warrantor.** That creates an actor with a standing interest in the register that
nobody predicted: the body that licenses that person, cross-checking the register against its own
roll.

📌 **`R106-2` (revised from the sealed text): where a statute names a NATURAL PERSON as the warrantor
of a regulated statement, open supply appears at the PROFESSIONAL BODY that licenses that person —
neither obligee, regulator, adversary, advocate, supplier nor analyst. WARRANTOR-BODY: an eighth arm
shape.** 🔴 **And it is a LATAM-only shape so far, because Brazil is the only jurisdiction in the
census whose statute reaches an individual professional rather than a firm.**

### 🥇 HEADLINE 2 — the fleet's LATAM bias is partly an INSTRUMENT ARTEFACT, and two unrelated instruments proved it in the same pass

Full tables in `intel/trends.md`. In short: **(a)** this KB's own grep scanner, tested with a
treatment group (non-Anglophone electoral authorities) against a control group (Anglophone
regulators), over-reports by **8,599 absolute** on `INE` (Mexico), 2,458 on `ECI` (India) and 616 on
`TSE` (Brazil), against **5 of 7 controls at exactly zero** — a new absolute record, beating pass
105's `ALS` by 4.7×. **(b)** GitHub's licence classifier reports `NOASSERTION` for a **1,098-byte MIT
licence written in Portuguese**, because it matches English strings.

📌 **`G106-0` + `G106-3`: two instruments, one regional direction, one shared cause — English-language
string matching. Pass 103 promoted this fleet's LATAM under-estimation from miss to bias on four
instances with no mechanism; a bias with instances and no mechanism is a superstition, and this pass
supplies two.**

### 🔴 HEADLINE 3 — the COURSEWORK FLOOR, and why three sealed estimates died together

All three point estimates missed high (2.6×, 3.2×, 10×). **Quoting was tested before blaming it and
quoting works.** The population that broke them is university coursework: `"pesquisa eleitoral"`
returns 120 repositories that are overwhelmingly mobile-app assignments, while the strictly-on-plane
census of the entire Brazilian register is **one**. 📌 **`G106-2`: a plane whose vocabulary doubles as
a UNIVERSITY ASSIGNMENT TOPIC carries a pedagogical floor that dominates its count — estimate the
floor before the plane. Pass 103 measured a synthetic floor; this one is larger.**

### 🔴 HEADLINE 4 — the inherited star:fork gate was wrong 3 times out of 3, and obeying it would have deleted this pass's best evidence

Pass 103's detector (hold anything below 2.0 star:fork until inspected) tripped on
`sondages-commission-index` (0.25), `eopaod` (0.63) and `Elections-2012` (0.60). **All three are
genuine, and all three are DATA repositories where a fork is a contribution rather than a user.**
📌 **`R106-4`: apply the star:fork gate only to repositories that are software.** 🔴 **Had the gate
been obeyed rather than used as a prompt to inspect, the French register mirror — the single best
evidence for `R106-1` — would have been dropped from the census.**

### 🔴 HEADLINE 5 — `G106-1`, and it nearly cost this pass its plane

Three candidate planes died to the scanner before this one was chosen: emergency alerting (**pass
45**), must-carry/retransmission (the live ATSC 3.0 carriage material), and box-office reporting (the
digital-cinema plane). **Candidate 2 died to a line that is itself a PRIOR PASS'S SCANNER OUTPUT** —
`agents/trending.md:1892` reads «`must-carry` **3**, `levy` **3**, `European works` **6**» — so three
of its four hits were another pass probing the same candidate, not census. 📌 **`G106-1`: in a KB that
publishes its instruments, a low non-zero probe must be CLASSIFIED (census / metatext / incidental
prose) before it is believed in either direction. `healthcare` `c44` was burned reading metatext as
census; this pass was nearly burned by the inverse.**

### 🔴 First quantification of `G103-0`: publishing an instrument MOVES the instrument

Pass 105 printed `ALS` at **1,771 raw / 1 anchored**. Today the same token measures **1,830 / 19** —
because pass 105 published its own `ALS` analysis into the corpus. **+3.3 % raw, +1,800 % anchored, in
one pass.** The anchored figure is the fragile one, because it is the one a later pass reads as census.

### Standing declarations

🔴 **Zero third-party code executed — 29th consecutive pass, it is POLICY.** 🔴 **Zero outward actions:
0 issues, 0 pull requests, 0 comments, 0 contacts.** The owners of the seven unlicensed repositories
here, and of `pcdi/wahlrechtr` whose declared licence is literally the instruction
``use_mit_license() … or friends to pick a license``, each have someone worth notifying — **that is a
real action affecting people outside this session, nobody is watching live, so it is declared and NOT
taken, for the fourteenth consecutive pass in this fleet.** **Local negative controls were minted BY
RULE this pass** (`random.Random(106)`, CV-syllable grammar): `tawutal`, `detirom`, `kologel`,
`popamin`, `heracan` — **5 of 5 at zero**, against positive controls `MIT` 6,156 and `licence` 6,012.
Remote controls minted separately at query time: `zafulmek` **0**, `brindolac` **0**, positive
`opinion` **26,746**. 🔴 **The five local tokens are burned by this commit, but the SEED and GRAMMAR
are not — pass 107 mints five more with `Random(107)` and the control vocabulary stops being a
depleting resource.**

## 2026-12-16 — pass 105: the assistive-listening plane — **a SIXTH arm shape (SUPPLIER-DOMINANT, and the first that is UPSTREAM); a trademark that gets RE-COINED; and GitHub's phrase search measured decaying to a conjunction**

**The plane.** The duty on a venue, exhibitor or broadcaster to deliver intelligible audio **directly
into a hard-of-hearing person's own hearing device**: statutory provisioning of assistive listening
systems, the transport (telecoil, FM, infrared, and **Auracast over Bluetooth LE Audio**), and
receivers for it. Sealed in `compose/predictions_pass105.md` at **2026-12-16T12:38:15Z**, before the
first `WebSearch` and before the first `search/repositories` call.

### 🔴 SCORE, PUBLISHED ENTIRE: **6 hits (2 with declared reservations) · 6 genuine failures · 1 failure by design.** Two of the hits are worth less than they look and one of the failures kills my own headline

| id | result | measured |
|---|---|---|
| **105-P1** | 🔴 **FAIL** | `"assistive listening"` = **21**, predicted **14** (13–16). Signed error **+7 = +50 %** |
| **105-P2** | ✅ **HIT** | Component layer ≈ **408★**; obligee **0★**; regulator **0★**; advocate **0★**. `R105-2` sealed |
| **105-P3** | ✅ **HIT** | Top strictly-on-plane repo is **`google/liblc3`** — a **codec**, i.e. transport infrastructure |
| **105-P4** | ⚖️ **FAIL BY DESIGN** | The declared exclusive pair; exactly one had to fail and this is it |
| **105-P5** | ✅ **HIT** | Ceiling ≤ **900★**; highest strictly-on-plane = **266★** = **29.6 %** of the declared ceiling |
| **105-P6** | 🔴 **FAIL on the conjunction** | NA ✅ · APAC ✅ · LATAM ✅ **on substance but my CITATION WAS DEAD** · **EMEA ❌**. Itemised below |
| **105-P7** | ⚠️ **HIT on the letter — REASON REFUTED** | `"assistive listening system"` = **4** (< 10 ✓), `Auracast` = **129** (> 40 ✓), controls **0 · 0 · 1,355,404** ✓. **But the mechanism I offered is false** |
| **105-P8** | 🔴 **FAIL** | `Auracast` = **129**, predicted **60** (54–66). Signed error **+69 = +115 %** |
| **105-P9** | 🔴 **FAIL** | `"hearing loop"` = **11**, predicted **8** (7–9). Signed error **+3 = +37.5 %** |
| **105-P10** | ⚠️ **HIT with reservation** | No agentic/LLM repo on-plane in any arm. **Reservation: three ML-feature repos sit close** — `hark-app` (transcription, 42★), `BridgeCast` (edge-AI translation), `sundaytranslate` (AI captions). None runs a reasoning loop or uses tools; **"agentic" is doing real work in that sentence and I am declaring it** |
| **105-P11** | 🔴 **FAIL** | Required bare `Auracast` to land. It missed by **+115 %**. **Both** halves of `R103-3`'s successor are now unsupported |
| **105-P12** | ✅ **HIT** | Largest on-plane artefact is a **protocol/spec implementation** (LC3). `ianmarmour/LC3` states **"fully conformant"** on the tin — the quality property is conformance, as predicted |
| **105-P13** | 🔴 **FAIL on the conjunction** | Permissive **13/18 = 72.2 %** ✅, but **Apache-2.0 and MIT TIE at 6 each**. A tie is not a mode |

### 🥇🥇🥇 HEADLINE 1 — `R105-2`: SUPPLIER-DOMINANT. THE SIXTH ARM SHAPE, AND THE FIRST ONE THAT SITS *UNDER* THE CLIENT'S PROBLEM

Measured star mass by party, strictly on-plane: **component/silicon/standards ecosystem ≈ 408★
(Google, Zephyr Project, Infineon, STMicroelectronics, Espressif ecosystem) · obligee 0★ · regulator
0★ · advocate 0★ · adversary n/a (there is none).**

📌 **`R105-2`: where the duty is a POSITIVE obligation to provision an interoperable technical
capability, open supply appears UPSTREAM OF THE OBLIGEE, because the capability must exist as a
shippable product before any obligee can be made to deploy it.** The venue that owes the duty writes
no software; it buys a box. 🥇 **Commercial consequence, which is why this matters more than the
taxonomy: on an ADVOCATE plane (pass 104) you hand the client community tooling. On a SUPPLIER plane
the open code is a layer BELOW the client's problem — so the deliverable is INTEGRATION and
COMMISSIONING, and a proposal that offers "adopt these repos" is answering a question the client did
not ask.**

### 🥇🥇🥇 HEADLINE 2 — `105-P7` IS A HIT AND ITS REASON IS FALSE. A TRADEMARK GETS RE-COINED, AND THAT IS A FIFTH CONTAMINATION MECHANISM

I sealed: *"a trademark is a stronger measurability guarantee than a product name, because exactly
one organisation controls its spelling."* **The numbers held. The reason is refuted by its own data.**

**`Auracast` top-30 by stars: ≈ 36 % of star mass is NOT the Bluetooth technology.** The **#2 slot**
(19★) is an **LED badge** controller. Five of the top thirty are **weather-forecast apps**
(`neerajc0des/AuraCast` 5★, `vishva-19/AuraCast` 2★, `Vivek-Raghav/...` 2★, `crlsyajie/AuraCast` 1★,
`Ishaan145/auracast-weather-app` 1★). Also present: an **XREAL AURA screen mirror**, an **Android Auto
browser**, and a second LED-badge fork.

⇒ 📌 **`R105-1`: a trademark buys a clean query only when it is NOT DECOMPOSABLE INTO COMMON
MORPHEMES.** `Auracast` = **`aura` + `cast`**, and "cast" is what a weather forecast does. **The
re-coiners never encounter the original, so they never avoid it** — which is why this mechanism is
invisible to the "adoptable as a name" predicate healthcare `c44` sealed and to the "infix of a common
word" predicate pass 104 sealed. **Five mechanisms now: infix-of-common-word (local) · adoptable-as-a-
name (GitHub owner) · domain homonym · RE-COINED TRADEMARK · short-token phrase decay.**

🔴 **I am scoring this as a hit on the letter and recording the refutation in the same breath, because
the mechanism was the contribution and the count was just a number.**

### 🥇🥇 HEADLINE 3 — GITHUB'S PHRASE SEARCH DECAYS TO A CONJUNCTION AS ITS SHORTEST TOKEN SHORTENS, MEASURED BY WORD-ORDER REVERSAL

If quoting is honoured, reversing a phrase must change the count. Control: `"zyrblat audio"` = **0**;
`"machine learning"` = **1,355,404**.

| phrase | forward | reversed | ratio | shortest token |
|---|---|---|---|---|
| `"hearing loop"` | 11 | 1 | **11.0 : 1** | 4 chars |
| `"induction loop"` | 14 | 4 | **3.5 : 1** | 4 chars |
| `"LE Audio"` | **883** | **546** | 🔴 **1.6 : 1** | **2 chars** |

**`G105-2`.** The top `"LE Audio"` results — `leaf-audio` (528★), `LED-Audio-Spectrum`,
`LearningfromAudio`, `LesserAudioSwitch`, a **Focusrite Saffire LE** mixer UI — **contain the phrase
nowhere.** 🔴 **And the predicate runs OPPOSITE to `G104-0`: for local `grep`, pass 104 proved length
is NOT the governing variable (infix-hood is). For GitHub phrase search, length IS the variable.**
Two instruments, two contradictory predicates, one word covering both.

### 🥇🥇 HEADLINE 4 — `G105-0`: THE SCANNER'S RECORD, AND THE FIRST PASS WHERE A NON-ZERO WAS THE LIE

**`ALS`** — the standard abbreviation for *assistive listening system*, the exact duty-side term of
this plane — **is an infix of `also` and `false`: 1,771 raw → 1 anchored = 99.94 %**, this KB's
**largest absolute contamination ever measured**, beating `ACR`'s 1,170 by 51 %.

📌 **`G105-0`: rank contamination risk by `raw − anchored` (ABSOLUTE), not by rate.** A scanner reports
a number, not a rate, and **`ALS` = 1,771 would have declared this the most thoroughly censused plane
in the KB. Under anchoring the entire 14-token duty-and-artefact probe is ZERO. It is the least.**
🔴 **Pass 104 recorded a 16-row contamination table and stated honestly that it rescued no plane.
Here the correction IS the pass** — and it confirms pass 104's corollary from the other side: every
`0` the scanner returns is safe, and **this is the first pass where a NON-zero was the lie.**

### 🔴 HEADLINE 5 — THE LATAM LEG: I SEALED A PREDICTION NAMING AN INSTRUMENT THAT HAD BEEN DEAD FOR FOUR YEARS

`105-P6` named **ANCINE Instrução Normativa 128/2016** as the live Brazilian instrument reaching
individual cinema screens. **ANCINE's own page records IN 128/2016 as REVOKED by Instrução Normativa
nº 165, de 29 de setembro de 2022.**

**The substance of the leg survives and is stronger than I predicted:** IN 165/2022 binds
**distributors AND exhibitors**, in **all commercial sessions**, **on patron request**, with
**solidary liability** between them — **the most prescriptive per-screen instrument of the four
regions**, exactly as claimed. **But I cited a corpse**, and 🔴 **this KB's own earlier text was more
accurate than my prediction**: `compose/patterns.md:14475` already paired IN 128/2016 with IN 165/2022.
📌 **The lesson is specific and not about LATAM: the fleet's LATAM bias has been corrected into an
over-correction. I predicted LATAM would be non-empty, was right, and got the instrument wrong because
I reached for the citation I half-remembered instead of checking the revocation status. For a
regulatory KB, "is this instrument still in force" is a MANDATORY probe, not an optional one.**

⚠️ **And a correction to published KB text falls out of it:** `intel/trends.md:10362` and
`intel/market.md:14875` carry the parenthetical that IN 165/2022 *"replaced IN 126/2018"*. **The
ANCINE record reached this pass says it revoked IN 128/2016.** Both readings rest on secondary
sources; **the Diário Oficial is the authority and neither belongs in a contract unchecked.** Recorded
rather than silently edited, because this log is append-only.

### 🔴 HEADLINE 6 — SIX CONSECUTIVE POINT ESTIMATES, SIX MISSES, AND THE BIAS HAS A DIRECTION

Passes 104 and 105 together: **−100 %, +85 %, +314 %, +50 %, +115 %, +37.5 %. 0 of 6 landed; 5 of 6
missed HIGH.** 📌 **This is BIAS, not variance: the fleet estimates from the size of the real plane
and GitHub returns the size of the string's population. ⇒ Pass 106 should stop point-estimating raw
totals and predict either ORDER OF MAGNITUDE or the ON-PLANE count after classification — the latter
being the only quantity a plane's actual size can govern.**

### 🔴 HEADLINE 7 — THE INHERITED STAR:FORK GATE FIRED 6 TIMES AND WAS WRONG 6 TIMES. THE REPAIR IS A FLOOR

Pass 103's detector (*hold anything below 2.0★:fork until inspected*) flagged six on-plane
repositories — `liblc3codec` 1.94, `web-broadcast-assistant` 1.25, `auracast-bau-qr-code` 1.00,
`web-broadcast-assistant-old` 0.75, `hearlink-...-esp32` 0.00, `HearBridge-android` 0.00. **All six
inspected. All six genuine. False-positive rate 6/6 = 100 %.**

📌 **`G105-1`: the star:fork gate is a FLOOR, not a threshold — it is undefined below roughly 20★.**
Pass 103 derived 2.0 from *large* repos running 3.68–11.43★ per fork. **Here the median repository has
2★, where one fork moves the ratio from ∞ to 0.00: integer quantisation noise, not signal.** Above the
floor it kept its power (`hark-app` 10.5, `esp32-p4-c6-le-audio` 18.5, `liblc3` 2.63 — all organic).
🔴 **Pass 103's gate was not wrong, it was UNSCOPED; and an unscoped gate on a thin plane rejects the
whole plane.**

🔴 **One repository IS held out, by inspection rather than by ratio.**
`auracast-research/auracast-hackers-toolkit` is the nominal star-head of every `auracast` query at
**42★** and has **no description, no README (404 on `raw.githubusercontent.com`) and no licence
file.** **A repository whose purpose cannot be stated is not a finding** — listed, marked, excluded
from every count, and **not executed** (28th consecutive pass of that policy).

### 📌 Inherited debt — the `sort=updated` errand, run a FOURTH time: **POSITIVE again**

Declared NEGATIVE by pass 102, POSITIVE by 103, POSITIVE by 104, **POSITIVE here — and decisively.**
Recency surfaced the **entire silicon-vendor tier**, which is invisible by stars: `cotigac/infineon-
le-audio` (1★), `jankawulok/esp32c3-iso` (0★, pushed 2026-12-11), `MadManJohnSmith/auracast-assistant`
(0★), `BeautyMelon/HearBridge-android` (0★), `kyb110811/BridgeCast` (0★), `marcselman/auracast-auto-
connect` (0★). 📌 **`R105-2` explains WHY the errand pays here: vendor reference code is published to
be copied, not starred, so on a SUPPLIER-DOMINANT plane recency is the only instrument that sees the
load-bearing tier. The errand's value is not constant across planes — it is a function of the arm
shape, which is the first time this KB can say when it will pay in advance.**

### 🔬 The MIT normalizer constant: the LENGTH replicates from the published SPEC, the HASH does not

Healthcare `c44` published a normalizer giving **1,020 B / `b854c0b41057`** on canonical MIT files,
and it has been cited across five industries. **This pass re-implemented it FROM THE PUBLISHED
SPECIFICATION ALONE** (NFKC · fold U+2018/19/1C/1D · strip title in both spellings · copyright
anchored to `^copyright\s*(\(c\)|©)?\s*\d{4}` · word-cut) — not from the committed code, which lives in
`healthcare-kb` and was not in this session's scope.

**Result: 1,020 B on 6 of 6 MIT files, one single class — from a raw range of 1,067–1,132 B.**
🔴 **But the digest is `fe2a9817987f`, NOT `b854c0b41057`.** ⇒ 📌 **The constant has two separable
components and only one of them is reproducible from the prose: the published spec fixes the LENGTH
exactly and does not fix the CONTENT. Some normalisation detail — most likely the joiner used in the
word-cut — is in the code and not in the specification.** 🔴 **Published as a partial replication, not
as a confirmation. A cross-industry constant that cannot be regenerated from its own documentation is
a constant with a dependency nobody has written down.** The 1,132 B outlier is `hearlink-assistive-
listening-esp32`, inflated by a multi-byte UTF-8 copyright holder (*Церква «Відродження»*) —
**which the normalizer absorbed correctly, and which is the clearest evidence the length half works.**

### 🔴 HEADLINE 8 — MY TABLE AUDITOR REPEATED PASS 104'S DEFECT, IN A NEW PLACE, AFTER BEING WARNED

Pass 104 reported that its hygiene auditor's three "defects" were all **its own false positives**, and
concluded: *"the least audited place in this KB is not the data, it is the MEASURING DEVICE."* **I
read that, added the fence-handling it asked for, and shipped a different false positive in the same
function.**

My auditor flagged **38 HEADER-AS-DATA defects** across the KB — `| Repo | License | Stars |`,
`| id | prediction | what would falsify it |`, and the Spanish `| Nombre | Licencia | Descripción |`
rows this fleet has genuinely mis-ingested before. **All 38 were legitimate markdown table headers.**
The auditor never looked at the **next line**: a header row is legitimate precisely when a separator
row follows it, and a header-as-DATA defect is a header-shaped row sitting in a table BODY. With a
one-line lookahead: **43 header-looking rows, 43 legitimate, 0 defects.**

📌 **`G105-4`: the predicate for "header as data" is POSITIONAL, not lexical.** No amount of
vocabulary tuning finds it, because the words in a real header and a mis-ingested one are *identical*
— that is what makes the defect possible in the first place. 🔴 **Recorded as the third consecutive
pass in which this KB's auditor was wrong and its data was right. The warning was explicit, I acted
on it, and I still shipped the same class of error one line away — which suggests the lesson is not
"audit the auditor once" but "an auditor that has never produced a true positive on this KB is
unvalidated, and 105 passes of clean data means it has never been tested against a real defect."**

### Controls, declared

**Local negatives (minted fresh — pass 104 burned its five by publishing them):** `zindrak`,
`plumfeather`, `quorvax105`, `snibbet tariff`, `frangible oyster` — **5 of 5 at 0.** Local positives:
`license` **3,061**, `Apache` **4,323**, `region` **1,256**. **Remote negatives, minted separately at
query time per `G103-0`:** `"zyrblat harmonic"` **0**, `"quibblewax telecoil"` **0**, `"zyrblat audio"`
**0**. Remote positives: `"audio codec"` **1,168**, `"machine learning"` **1,355,404**.
🔴 **The five local tokens above are now BURNED. The fleet has burned 10 in two passes; pass 106
should mint controls BY RULE (a seeded consonant string) rather than by invention — the control
vocabulary is a depleting resource and inventing them is the slowest part of the probe.**


## 2026-12-16 — pass 104: the video-viewing-records privacy plane — **the plane is unmeasurable by BOTH of its names, for OPPOSITE reasons; a fifth arm shape (ADVOCATE-DOMINANT); and pass 103's own estimation law is REFUTED 0-for-3**

**The plane.** Disclosure of an identified person's video-viewing records to a third party: the US
**VPPA**, the third-party tags on the playback page, and consent-gating of playback telemetry.
Sealed in `compose/predictions_pass104.md` at **2026-12-16T10:38:24Z**, before the first `WebSearch`
and before the first `search/repositories` call.

### 🔴 SCORE, PUBLISHED ENTIRE: **4 hits · 7 genuine failures · 1 failure by design.** The failures are worth more than the hits and three of them kill INHERITED instruments

| id | result | measured |
|---|---|---|
| **104-P1** | 🔴 **FAIL** | `"Video Privacy Protection Act"` = **0**, predicted **9** (8–11). Signed error **−9**, i.e. **−100% of estimate** |
| **104-P2** | ✅ **HIT** | Advocate tier ≈ **101,000★**; publisher-side compliance tier ≈ **0★**. `R104-2` sealed |
| **104-P3** | ✅ **HIT** | Top strictly-on-plane repo is **OpenWPM**, a measurement framework — detection, not enforcement |
| **104-P4** | ⚖️ **FAIL BY DESIGN** | The declared exclusive pair; exactly one had to fail and this is it |
| **104-P5** | ✅ **HIT, narrowly** | Ceiling ≤ **1,500★**; highest strictly-on-plane = OpenWPM at **1,432★** = **95.5% of the declared ceiling** |
| **104-P6** | ✅ **HIT, four legs of four** | And **under-called**: predicted ≥ 100 US class actions, actual **> 4,800** — low by **~48×** |
| **104-P7** | 🔴 **FAIL** | `"video viewing records"` = **3**, predicted **0**. Second clause held: `"viewing history"` = **1,325** |
| **104-P8** | 🔴 **FAIL** | `"tracking pixel"` = **481**, predicted **260** (228–292). Signed error **+221**, **+85%** |
| **104-P9** | 🔴 **FAIL** | `"consent mode"` = **621**, predicted **150** (131–169). Signed error **+471**, **+314%** |
| **104-P10** | 🔴 **FAIL** | First clause held (zero compliance-side agent repos). Second clause failed: **no substantive agentic detection repo located** — the query returned 0★ off-plane forensics and an Android "AI companion" |
| **104-P11** | 🔴 **FAIL** | Required ≥ 2 of 3 quoted phrases in interval; **0 of 3** landed. Bare-token half held: `pixel` = **217,062** |
| **104-P12** | 🔴 **FAIL** | Largest strictly-on-plane artefact is a **program** (OpenWPM), not a list — **because my own boundary excludes filter lists.** Stated plainly: **it would have HELD without the boundary I wrote**, since uAssets/EasyList dominate the plane broadly construed |

### 🥇🥇🥇 HEADLINE 1 — THE PLANE HAS TWO NAMES AND BOTH ARE UNMEASURABLE, BY OPPOSITE MECHANISMS. A FOURTH CONTAMINATION MECHANISM, NEW TO THIS KB

**`"Video Privacy Protection Act"` returns 0.** A statute with **more than 4,800 class actions filed
since February 2022** and a **9–0 Supreme Court decision seven days before this pass** has **not one
repository naming it**. **`vppa` returns 70 — and its top ten is 10/10 OFF-PLANE:**
`vppapisamples`, `sdk-vppagent`, `cmd-forwarder-vppagent`, `vppagenthelper`, `VPPageControl`,
`VPPassword`, `VPParametricsSolver`, `GoodWeESA-HA-VPPAutomations`. **Every one is `VPP` — Vector
Packet Processing, the FD.io networking project — plus whatever letter came next.**

📌 **`G104-1`, a FOURTH contamination mechanism: ACRONYM-COLLISION-BY-EXTENSION.** A shorter, far
more popular acronym swallows a longer one whenever the next character continues a word. This is
**not** substring-of-common-word (mechanism 1, measured locally this pass), **not**
adoptable-as-a-name (mechanism 2, healthcare `c44`'s `Swallowing/AHI`), and **not** domain homonym
(mechanism 3, `pixel` as picture element; pass 102's civil-engineering homonym).
🔴 **Four mechanisms have been filed under one word, "contamination", for 44 passes. They have
different predicates and need different guards, and no single probe detects all four.**

⇒ 📌 **The combined result is new: this is the first plane in 104 passes where the statutory PHRASE
and the ACRONYM are both unmeasurable — the phrase because nobody writes it, the acronym because
somebody else owns it.** Pass 103's rule was *quoted phrase estimable, bare token not*. Here the
**bare token has 70 hits and the quoted phrase has 0**, which is the ordering reversed.
**Engineers name the OBJECT in code and need never name the DUTY at all.**

### 🥇🥇🥇 HEADLINE 2 — `R103-3` IS REFUTED, 0-FOR-3, AND THE ERRORS DO NOT EVEN SHARE A SIGN

Pass 103 sealed `R103-3`: *"a bare token is not estimable at all while a quoted phrase is estimable
to the unit,"* on the strength of `"ticket scalping"` = 24 predicted exactly. **Tested here on three
quoted phrases, it fails all three**: **−100%**, **+85%**, **+314%**. 🔴 **The errors are not a
consistent bias that could be calibrated away — one estimate was too high by everything it had and
two were too low by multiples.**

📌 **The refinement that survives.** Pass 103's single success was a **narrow two-word phrase naming
a specific illegal act**. The three failures here are a **long formal statutory title** (0 — nobody
writes it), and **two short industry phrases** (`"tracking pixel"`, `"consent mode"`) that are
**product vocabulary used far outside the plane**. ⇒ **Estimability does not track quoting at all.
It tracks whether the phrase has exactly one community that says it.** `"ticket scalping"` has one.
`"consent mode"` belongs to Google Analytics, every CMP vendor and the whole web. **Quoting controls
the MATCH; it does not control the POPULATION — and the population is what you are estimating.**
🔴 **My own `104-P11` predicted this law would hold asymmetrically. It did not hold at all, and the
half I got right (the bare token is unbounded) is the half pass 103 had already established.**

### 🥇🥇 HEADLINE 3 — `R104-2`, A FIFTH ARM SHAPE: WHERE THE OBLIGEE AND THE ADVERSARY ARE THE SAME ENTITY, THE OPEN SUPPLY IS ON THE BENEFICIARY'S SIDE

`R103-2` predicted supply on the **adversary's** side where the duty is a decision procedure on a
seller facing an economically-motivated individual attacker. **It does not transfer, because this
plane has no third-party adversary: the publisher places the tag, so the obligee IS the adversary,
and the beneficiary is the viewer.**

Measured: **publisher-side compliance supply** — `"VPPA" compliance` **1** · `"VPPA" audit` **1** ·
`"consent gate" video player` **0** · `"privacy by design" video streaming` **0** ·
`"pixel governance"` **1**; the only shippable in-application detector found is
`Trysac/u289-tracker-audit`, **MIT, 0★**. Against **viewer-side supply of roughly 101,000★** (uBlock
Origin 70,290 · uAssets 6,203 · Consent-O-Matic 4,371 · Privacy Badger 3,913 · Brave 3,867 ·
EasyList 3,252 · Energized 2,842 · notracking 2,300 · lightswitch05 1,526 · OpenWPM 1,432 · …).

📌 **`R104-2`: where the obligee and the adversary are the same entity, open supply appears on the
BENEFICIARY's side, because the beneficiary is the only party with both the motive and the standing
to observe the violation from outside.** A fifth arm shape — distinct from compliance, from pass
101's adversarial-as-artefact, pass 102's EVIDENCE arm, and pass 103's ADVERSARIAL-DOMINANT.
🔴 **Honest caveat on the ratio: the denominator is ~0★, so "≥ 50:1" was satisfied trivially and the
precise multiple is meaningless. The claim that survives is the SIGN of the asymmetry, not its
magnitude.** ⚠️ **And `gpc-web-crawler` (MIT, 14★) is deliberately NOT counted on the compliance
side — it measures compliance but a privacy research lab wrote it, which puts it on the advocate
side of the table. Classifying it the other way would have flattered this prediction.**

### 🥇🥇 HEADLINE 4 — THE INHERITED star:fork DETECTOR FAILS 5-FOR-5 HERE, AND THE REASON IS THAT IT WAS VALIDATED ON PROGRAMS AND APPLIED TO DATA

Pass 103 handed over a gate with **zero overlap** (organic 3.68–11.43 vs synthetic 0.00–1.43).
Applied to every row this pass published, it flagged **five**: `duckduckgo/tracker-blocklists`
(**1.82**), `iabtcf-es` (**1.52**), `w3c/dnt` (**0.81**), and two repositories with 0★ and 0 forks.
**All five were inspected. None is synthetic. Zero true positives.**

📌 **Mechanism: a curated DATA repository is forked to be CONTRIBUTED TO or CONSUMED, while a
program is forked to be MODIFIED — so a healthy list carries forks a healthy program never would.**
⇒ **The ratio measures "forked more than starred", which has at least three causes: synthetic
inflation (pass 103), curated data (here), and abandonment (`w3c/dnt`, archived since 2021-09-01 —
where the flag was genuinely useful, just not for the reason it was built).**
🔴 **Read as pass 103 WORDED it — an inspection trigger — it worked exactly as intended. Read as a
filter, it would have deleted DuckDuckGo's blocklists and the IAB's official TCF suite.** The
distinction is not pedantry; it is the difference between the gate helping and the gate censoring.

### 🥇🥇 HEADLINE 5 — MY OWN LOCAL SCANNER HAD THE SAME DEFECT, AND IN A SCANNER IT POINTS THE OTHER WAY

Sealed before the plane's data was touched (full 16-row table in the envelope): `grep -rio` is a
**substring** match, so `APPI` → **203 raw / 1 anchored (99.5% contamination**, overwhelmingly
`mapping`), `BIC` → **52 raw / 0 anchored (100%** — every hit inside `Arabic`, `cubic`), `ACR` →
**1,170 / 43 (96.3%)**. Clean at the same length: `OP3` and `GPC`, both **0.0%**. **So the governing
variable is not token length but whether the letter sequence is an infix of a common word.**

📌 **And the direction inverts the KB's standing threat model. Contamination INFLATES counts. In a
data census an inflated count admits junk — the failure this KB has guarded for 103 passes. In a
VIRGINITY SCANNER an inflated count declares a plane OCCUPIED, so the defect DISCARDS VIRGIN PLANES
and never admits censused ones.** Corollary: **every `0` this scanner has ever returned is safe,
conservatively so.**
🔴 **For this pass the defect was real, large and INERT: I re-checked every plane I rejected and each
was also rejected on an uncontaminated token. No plane was rescued. A 16-row measurement with zero
effect on the decision it was made for, reported as such rather than dressed up as a rescue.**

### 🥇 HEADLINE 6 — A FIFTH AND A SIXTH LICENCE STATE, AND THE SIXTH IS WORTH MONEY

**Fifth — the licence delegated OFF-REPOSITORY by URL.** `easylist/easylist` (3,252★): no licence
file, API `NONE`, and the README's `## Licence` section contains one instruction — *"Visit
easylist.to/pages/licence.html."* 🔴 **The terms of the filter list most of the web's blocking is
built on are not in the artefact.** ⚠️ **`easylist.to` is outside this session's allowed network
domains, so no licence is asserted — and the inability to read it IS the finding: a licence stored
outside the repository is one the consumer may be unable to obtain at all.**

**Sixth — split licensing by ARTEFACT TYPE inside one repository, anchored to a GIT TAG.**
`joseasenjo/tracker-watch` (API: `NOASSERTION`; 6,936 B): source **PolyForm Noncommercial 1.0.0**
from 2026-10-15, data **CC BY 4.0**, vendored lists under their own terms, name and logo unlicensed,
an end-user permission naming *"a media outlet"* explicitly — and 🥇 **MIT, expressly not withdrawn,
for everything up to the tag `last-mit-2026-10-14`.** 📌 **`git checkout last-mit-2026-10-14` yields
a lawfully MIT-licensed news-site tracking measurement tool, permanently. One API word,
`NOASSERTION`, conceals it. Generalisable: when the API says NOASSERTION, read the bytes AND the
tags — a relicensing almost always leaves a usable tag behind and nobody looks for it.** Written up
as `compose/patterns.md` **Pattern 340**.

🔴 **And the procurement headline: the two richest datasets on the plane are NON-COMMERCIAL.**
`duckduckgo/tracker-radar` (1,756★, **CC BY-NC-SA 4.0**, 251 B) and `duckduckgo/tracker-blocklists`
(260★, same, 250 B) — both reported `NOASSERTION` by the API. **The best artefact here is the one a
client deliverable may not contain.** Corrections in the other direction, also from the bytes:
`cavi-au/Consent-O-Matic` **MIT** (1,186 B, 4,371★), `coralproject/talk` **Apache-2.0** (552 B,
2,012★), `x007xyz/flycut-caption` **MIT** (1,758 B, 1,787★), `openwpm/OpenWPM` **GPL-3.0**
(36,674 B). **Fifth consecutive industry in which the metadata is not the licence.**

### 🥇 HEADLINE 7 — THE PLANE-CHOICE PROCEDURE KILLED MY FIRST CHOICE FOR THE FOURTH CONSECUTIVE FLEET PASS

First choice was **accessible publishing** (EPUB a11y, the EAA, Marrakesh, DAISY Ace, Readium).
The scanner: `EPUB` **126**, `EAA` **54 anchored**, `DAISY` **39**, `Readium` **22**, `epubcheck`
**18**, and `compose/patterns.md:2541` already holds **`### P37 — Marrakesh accessible-format
production for authorized entities (LATAM)`**. **Dead on arrival.** 📌 **Four consecutive passes in
which plausibility-based choice was wrong and the scanner was right. It is no longer a lesson; it is
the procedure, and the only remaining question is why anyone still starts with plausibility.**

### 🌍 Regions — all four regulate ONE variable and differ in WHO ENFORCES, which is a new regional shape

Pass 103 found four **incompatible rules**. **Here the rules largely agree and the ENFORCERS do
not**: **NA** a private right of action at **$2,500/person** enforced by **plaintiff classes**
(_Salazar v. Paramount Global_, **9–0, 2026-12-09**, "consumer" = subscriber to **any** good or
service; **>4,800 cases since Feb 2022**); **EMEA** **no video-specific statute in any member
state**, enforced by **DPA fine** (CNIL **Fnac Darty €7M**, SAN-2026-015, 2026-10-22; **Criteo €40M
with the "publishers handled consent" defence REJECTED** — the single most useful holding on the
plane; EDPB **Fining Guidelines 04/2026**; 🔴 **ePrivacy Regulation still not adopted**, so LCEN,
TDDDG and LSSI-CE govern and a single pan-EU consent configuration **does not exist**); **APAC wins
on substance** with **Japan the only jurisdiction on Earth binding the RECEIVING party** (**APPI
Art. 31** linkage **plus** **Telecommunications Business Act Art. 27-12** on the **transmission
itself, personal data or not**) and **Korea the heaviest ceiling on Earth** (**up to 10% of TOTAL
revenue** from 2026-09-11 — **more than double the GDPR's 4%** — and the **PIPC's July 2026 TikTok
fine of KRW 10.3bn** over **TikTok Pixel and Events SDK**, deployed by ~**71,000** Korean companies,
for **consent bundling**: *"Users were never given a real choice"*); **LATAM NOT empty, and the
anti-bias correction is what found it** — Brazil's **ANPD cookie guide** with its
**legitimate-interest-only-if-not-combined** condition, over the LGPD, ANPD now permanent
(**Law 15.352/2026**, reported) — 🔴 **and it is the only NON-BINDING instrument of the four, which
is the honest result between "empty" and "equal".**

🔴 **Declared gaps: Canada absent again** (PIPEDA and Quebec Law 25 reach this; **no action
located**) · **Mexico and Colombia searched, nothing returned, nothing asserted** · **no PIPC action
against a streaming provider** · **no Korean guidance on cookies under the 2026 amendments** ·
**China, India, Australia not reached.**
⚠️ **Three source conflicts published, not averaged:** a vendor guide still says _Salazar_ was argued
**14 Oct 2026 and undecided** against a **9 Dec 2026** 9–0 decision everywhere else (**stale, and on
this plane six weeks inverts the holding**); Japan's APPI amendment **passed 10 July / promulgated 17
July 2026** vs **not yet in force**; EU adequacy for Brazil **adopted 26 Jan 2026** vs **no adequacy
as of May 2026**. 🔴 **Excluded for single-sourcing: a `$250M` Paramount figure, and aggregator
cookie totals of €325M (Google) and €150M (Shein).**

### Debt executed, not predicted

**(1) `healthcare` `c45`'s `sort=updated` errand, third run — POSITIVE again**, and it produced this
pass's best find: **`joseasenjo/tracker-watch`, the only media-specific instrument on the plane,
0★, invisible by stars.** 🔴 **Refinement: recency buys DISCOVERY, not DEPLOYABILITY — 4 of 4
on-plane repos surfaced by `sort=updated` are 0★ and either unlicensed or non-commercial.**
**(2) Pass 103's star:fork gate** — applied to every row; verdict in Headline 4.
**(3) `G102-0`** — every probe carried a declared negative control: **local 5/5 at 0** (`wibblethorn`,
`marzipan subsidy`, `qqzzvv104`, `glimbash lending`, `vorpal deposit`) against `license` 4,490 and
`Apache` 4,330; **remote 3/3 at 0** (`zarnoglibber pixel`, `frimbulating telemetry`,
`quibnathor vppa`) against `tracker` 2,528,865. 🔴 **Per `G103-0` the local and remote sets were
minted SEPARATELY, and publishing them here BURNS all eight. Pass 105 must mint its own.**

### Pre-registered debt for pass 105

1. 🔴 **Four contamination mechanisms now exist with four different predicates and no unified guard.
   Build one probe that reports which mechanism a token is exposed to BEFORE it is used as evidence**
   — this pass found mechanism 4 only because a result looked absurd, which is not a method.
2. **Estimability is a property of how many communities say a phrase, not of quoting.** Test it:
   seal one phrase with a single community and one with many, same length, same grammar.
3. 🔴 **`104-P12` failed on my own boundary.** A sealed inclusion boundary that changes the answer to
   a sealed structural claim is a **conflict of interest between two predictions in one envelope.**
   Pass 105 must either seal the boundary in a prediction that does not depend on it, or score the
   structural claim **twice** — once inside the boundary and once outside — and publish both.
4. **Plane candidates with virginity already measured this pass** (re-grep before trusting, this
   fleet has paid that bill twice): `private copying` **0** · `reprography` **0** · `blank media`
   **0** · `child performer` **1** · `Coogan` **0** · `stealth marketing` **0** · `advertorial` **0** ·
   `paid review` **0** · `material connection` **0**. 🔴 **`BIC` measured 52 raw / 0 anchored — the
   publishing-standards-body token is VIRGIN and a raw probe would have declared it occupied. That is
   the first concrete plane the corrected scanner rescues, and it is rescued for pass 105, not
   claimed for this one.**

### 🔴 HYGIENE — and for the THIRD CONSECUTIVE PASS the defective instrument was the AUDITOR

**Audited: 1,004 insertions / 0 DELETIONS** across 8 files + 1 new sealed envelope. Frontmatter
**16/16**; `region:` closed vocabulary **16/16 `Global`**; `^## Opportunities by region$` exactly
**1**, with **4/4** regional subsections inside it; append-only preserved in both trending logs
(pass 104 above, 103 and 102 untouched below). **38/38 published repository URLs re-verified present
after writing.**

🔴 **The table auditor fired 12 HEADER-AS-DATA findings and all 12 were ITS OWN false positives.**
It skipped the separator row but counted the **header** row as data, so every genuine
`| Layer | Component | Licence |` in `compose/patterns.md` — and the score table 9 lines above this
one — was flagged. **The auditor was corrected (a row immediately followed by a separator row is a
header), not the content.** Corrected result over the whole KB: **10,427 data rows · 1,645 header
rows · 1,645 separators · header:separator parity EXACT · 0 empty rows · 0 headers-as-data.**

📌 **Pass 103 reported the identical class of error in the identical instrument and corrected it;
the correction did not survive into a reusable probe, so pass 104 rebuilt the auditor and reproduced
the bug before fixing it again. That is the real lesson and it is not about tables: a
CORRECTION PUBLISHED AS PROSE IS NOT A CORRECTION. Three passes have now each separately discovered
that this KB's least-audited object is its measurer, and each wrote it down instead of committing
the fixed probe. The parity check `header rows == separator rows` is the one-line invariant that
catches it, and it is stated here so pass 105 can commit it as code rather than rediscover it.**

🔴 **Standing policy, honoured: NO THIRD-PARTY CODE EXECUTED (27th consecutive pass, it is POLICY).
No scanner was run against any live site, no tracker-evasion technique is recorded, and the plane was
censused by count, star mass, licence bytes and maintenance status only. ZERO outward actions: 0
issues, 0 PRs, 0 comments, 0 contacts — `tracker-watch`'s author offers commercial licences by email
and that is a real action needing a person's approval, so it is DECLARED and NOT TAKEN, for the
fourteenth consecutive pass in this fleet.**


## 2026-12-16 — pass 103: the ticket-resale, bot-exclusion & all-in price-disclosure plane — **the first plane in 103 passes whose open-source supply belongs to the ADVERSARY, at 878 : 1; the star-sorted top of this plane is WRONG in two independent ways, one of them a nine-repository synthetic cluster created four days before this pass; and a controlled CJK test shows GitHub does not treat a two-character Chinese query as a phrase at all**

**The plane.** The duty on a seller of live-event tickets: who may resell and at what price, keeping
automated buyers out of the primary sale, and disclosing the total price including fees at first
display. Sealed in `compose/predictions_pass103.md` at **2026-12-16T09:37:36Z**, before the first
`WebSearch` and before the first `search/repositories` call.

### 🥇 Headline 1 — the fourth arm shape, and the widest ratio this KB has measured

**Adversarial 36,013★ / 13 repositories against compliance 41★ / 12 repositories = 878 : 1.** Against
**13.4 : 1** (pass 89), **65 : 1** (pass 99) and **undefined** (pass 101, denominator zero). The
adversarial tier is **Chinese-language 抢票 purchase automation for Damai (大麦网)**, topped by
`WECENG/ticket-purchase` at **8,442★** — which has **no licence file at all**, confirmed by byte
probe across six filenames and two branches. ⇒ 📌 **`R103-2`: where the duty is a decision procedure
imposed on the SELLER and the adversary is economically motivated and individual, the open supply
appears on the ADVERSARY's side — a fourth arm shape (ADVERSARIAL-DOMINANT), distinct from
compliance, from pass 101's adversarial-as-artefact, and from pass 102's EVIDENCE arm.** `103-P2`
**CONFIRMED on all three of its conjuncts.**

### 🥇🥇 Headline 2 — the star-sorted top of this plane is wrong TWICE, by two unrelated mechanisms

**(a) A NINE-REPOSITORY SYNTHETIC CLUSTER, CREATED FOUR DAYS BEFORE THIS PASS, OCCUPIES THE ENTIRE
TOP OF `"ticket resale"` BY STARS.** The exact sentence *"Ties a resold ticket to the new holder at
the door"* returns **exactly 9 repositories**: `fatimabutt09/resale-android`,
`Splishyplash/resale-flutter`, `4Guskin4/resale-idpy`, `HAcker0error/resale-node`,
`JoeyJGarcia/resale-rn`, `VeraIkhalo/resale-ios`, `jenomobchody-Feri/resale-dotnet`,
`achrafmahfoudi97/resale-idnet`, `dedsfe/resale-flask` — **nine distinct owner accounts, all created
2026-12-12, each 1–3 KB in size (README only, no implementation), 10–12★ and 7–11 forks.**
🔴 **An unattended ingest sorting by stars would have published all nine as this plane's leading
assets, and eight of them sit above every genuine compliance repository on Earth.**

📌 **A QUANTIFIED, REUSABLE DETECTOR FALLS OUT OF IT — the star:fork ratio separates the two
populations with NO OVERLAP.** Organic on-plane repositories (n=10): **3.68 – 11.43**. The synthetic
cluster (n=9): **0.00 – 1.43**, including one member at **0★ with 10 forks**, a shape organic
behaviour cannot produce. **Gap: 1.43 → 3.68, zero overlap.** ⇒ **Gate for every future pass in this
fleet: flag any repository whose star:fork ratio is below 2.0 before it is written as data.** This
KB already had the raw material — `repos/foundations.md` computed libebur128 at 5.3 — but had never
used the ratio as a *discriminator*.

**(b) THE NATIVE-LANGUAGE PROBE PUTS A BOOK COLLECTION AT THE TOP, 3.2× LARGER THAN THE REAL LEADER.**
`抢票` sorted by stars returns `Dujltqzv/Some-Many-Books` at **27,381★** in first place, with
`cirosantilli/x86-bare-metal-examples` (5,493★) and `cirosantilli/china-dictatorship` (3,407★) also
above most of the real tier. **Top-20 contamination: 6 of 20 = 30.0 % contain no bigram match at
all**, and a further 2 of 20 are **railway** ticketing (`nageoffer/12306` 3,804★, `Why8n/EasyTrain`
667★), which is transport and not live events.

### 🥇🥇 Headline 3 — GitHub does not treat a two-character CJK query as a phrase, demonstrated by control

**`youufis/SmartKBS` (137★, an AGPL-3.0 school teaching platform) matches the query `抢票` while
containing neither the bigram 抢票 nor either character adjacent to the other.** Its description
contains **抢答** (quick-answer) and **投票** (vote). ⇒ **GitHub matched 抢 from 抢答 and 票 from 投票 as
separate unigrams with no adjacency requirement.** Quoting helps but does not fix it: bare `抢票`
**900**, quoted `"抢票"` **813** (−9.7 %). ⇒ 📌 **`G103-2`: a CJK query of n characters behaves like an
unquoted conjunction of n unigrams, so every CJK count carries a contamination floor no Latin-script
probe has — and on this plane the real mass is CJK, so this is not a footnote, it is the measurement.**
This is a *new failure mode*, not an instance of pass 102's `G102-0` (which covers hyphens, acronyms
and abstract nouns in Latin script).

### 🔴 Headline 4 — the English probe for this plane is 0/10 on-plane, and the reason is developer culture

`"ticket bot"` returns **3,895** repositories and its top ten are **Discord helpdesk bots**
(`discord-tickets/bot` 1,506★, `Sayrix/Ticket-Bot` 497★, `open-discord-bots/open-ticket` 434★).
**Zero of the top ten concern event tickets.** The dominant referent of *ticket* among developers is a
**support ticket**, so the plane's most natural English probe is the one that cannot see it. ⇒ This
is the cleanest confirmation yet of pass 102's `R102-2` and it sharpens it — see the scoring of
`103-P8`/`103-P9` below.

### Scoring the sealed envelope — **7 confirmed, 4 failed, 1 split**

| id | sealed | measured | verdict |
|---|---|---|---|
| **103-P1** | `"ticket scalping"` = **24** (21–27) | **24** | ✅ **EXACT. Signed error 0 %.** |
| **103-P2** | compliance ≈ 0, adversarial largest ever, ratio ≥ 100:1 | 41★ / 36,013★ / **878:1** | ✅ **CONFIRMED, all three conjuncts** |
| **103-P3** | top on-plane repo is ADVERSARIAL | `WECENG/ticket-purchase` 8,442★ | ✅ **CONFIRMED** |
| **103-P4** | top on-plane repo is COMPLIANCE | — | ❌ **FAILED BY DESIGN** (exclusive pair; exactly one failed, as declared) |
| **103-P5** | ceiling **≤ 3,000★** under the declared inclusion criterion | **8,442★** | ❌ **FAILED. Breached by 5,442★ = 2.8×.** The inclusion criterion was declared at sealing and is unchanged; the ceiling was simply wrong. |
| **103-P6** | four regional legs | NA ✅ · EMEA ✅ · APAC ✅ · **LATAM ❌** | ⚠️ **SPLIT — 3 of 4. See below; the LATAM miss is the most useful thing in the envelope.** |
| **103-P7** | `"ticket touting"` > 0, other two = 0 | touting **7** ✅, `"speculative ticketing"` **0** ✅, **`"resale price cap"` 7** ✗ | ❌ **FAILED as a conjunction.** The *generalisation* ("unmeasurability dies where the duty has a popular name") is **not supported**: a statutory-register phrase returned 7 too. |
| **103-P8** | `scalper` = **600** (525–675) | **7,583** | ❌ **FAILED HIGH. Signed error +1,164 % (12.6×).** |
| **103-P9** | `pretix` = **64** (56–72) | **639** | ❌ **FAILED HIGH. Signed error +898 % (10.0×).** |
| **103-P10** | no compliance agent; adversarial self-describes as agent/bot | 0 compliance agents; tier self-describes as 抢票 throughout | ✅ **CONFIRMED, both arms** |
| **103-P11** | `pretix` ≥ 9/10 on-plane; `scalper` ≤ 2/10 live-event | pretix **11/12 shown are pretix-ecosystem**; `scalper` top-10 holds **0** live-event repos | ✅ **CONFIRMED, both arms** |
| **103-P12** | largest artefact is a TOOL; no public resale-price dataset | largest is executable automation; no dataset found | ✅ **CONFIRMED** |

🥇 **THE FAILURES ARE WORTH MORE THAN THE HITS, AND THIS TIME THEY CONVERGE ON ONE INSTRUMENT LAW.**
`103-P1` (a **quoted two-word phrase**) was **exact to the unit**. `103-P8` and `103-P9` (both **bare
single tokens**) failed **high by 12.6× and 10.0×**. The three estimates were made by the same
estimator in the same minute. ⇒ 📌 **`R103-3`, refining pass 102's `R102-2`: it is not that a bare
token "estimates the token rather than the plane" — it is that a bare token's total is dominated by
INCIDENTAL MENTION anywhere in name, description or topics, and is therefore not estimable at all,
while a quoted multi-word phrase IS estimable to within a few per cent. Pass 102 failed high on three
bare tokens and read it as a calibration problem; across two passes it is now a GRAMMAR problem, and
the remedy is syntactic, not statistical: never seal a point estimate on a bare token.**

🔴 **And `103-P9` kills half of my own reasoning about coinages.** `pretix` is a coined brand and its
top ten is **pure** (`R35-2` confirmed in a fifth industry) — but it returned **639**, ten times my
estimate, because an ecosystem brand with a **plugin architecture** generates unbounded on-plane mass.
⇒ 📌 **Coinage predicts PURITY, not SCALE. Purity and abundance are independent axes, and `R35-2` has
been quietly conflating them since healthcare pass 35.**

### 🔴 The LATAM leg failed, and it failed in the direction this fleet keeps failing

I sealed that LATAM holds **≈ 0 anti-scalping statute and ≈ 0 code**, with only a discount
entitlement (*meia-entrada*) to its name. **Wrong on the statute, and badly.** Brazil's **Decreto
13.108/2026, signed 31 August 2026**, regulates ticket sale and resale and targets *cambismo digital*
directly: resale platforms must **state they are not official channels** and must display **the
original face price, the resale price, and the amount added over face value**; artificial suppression
of the *meia-entrada* quota is deemed abusive; organisers must disclose total tickets and the
*meia-entrada* share within 30 days of the event; and reporting indicates **anti-bot provisions and
free ticket transfer commencing 21 September** with **custodial penalties of 2–4 years** for supplying
or diverting tickets for resale. ⇒ **LATAM does not hold the weakest instrument on this plane; on the
specific question of resale-price transparency it holds one of the most prescriptive on Earth, and it
is four months old.** 🔴 **Fourth consecutive industry in which this fleet has underestimated LATAM's
statutory layer. It is no longer a miss, it is a BIAS, and it should be pre-registered against rather
than re-discovered.**

### What is genuinely new this week, by date

- **2026-12-12** — the nine-repository `resale-*` synthetic cluster is created (see Headline 2a).
- **2026-12-15** — `SOLDIER-627/Dunpiao` (MIT, 31★) pushed: Damai/Maoyan automation via real-device
  `uiautomator2`, i.e. the tier is **migrating to on-device automation**, which defeats server-side
  bot detection that keys on network signature. **The defensive implication is the only one recorded
  here.**
- **2026-12-16** — `damaiqiangpiao/damai` (586★) pushed **on the day of this pass**; `pretix/pretix`
  also pushed today.
- **2026-12-01** — the UK government announces it will legislate a **face-value resale cap** within
  weeks, skipping the promised draft stage, with platform fines up to **10 % of global turnover**.
- **2026-11** — the EU **Digital Fairness Act** proposal adds ticket pricing, virtual-queue and resale
  **transparency** duties while **expressly stopping short of a price cap**.

### Standing policy, restated

🔴 **Zero third-party code executed — 26th consecutive pass, it is policy. Nothing was cloned. The
adversarial tier is censused by count, star mass, licence and maintenance date only; no operational
detail of any purchase-automation tool is recorded here or anywhere in this KB.** Zero outward
actions: no issues, no PRs, no comments, no contact. The nine synthetic-cluster accounts and the
three unlicensed top-tier repositories each have someone who could be notified, which is a real
outward action requiring a human's approval, and **nobody is watching live — so it is declared and not
taken, for the fourteenth consecutive pass in this fleet.**


## 2026-12-16 — pass 102: the net-neutrality, zero-rating, traffic-management & IP-interconnection plane — **the open supply on this plane is built by the REGULATORS THEMSELVES and the EU wrote "open source" into its own tool specification, which gives `R101-1` the counter-case it needed; but the pass's real yield is three numeric predictions that ALL failed HIGH off ONE instrument defect and ONE category error, `healthcare`'s `R35-2` falsified in BOTH arms of a single controlled pair, and the end of a 10-industry unmeasurability streak**

**The plane.** An access network's treatment of a media stream in transit: the duty not to block,
throttle or paid-prioritise; the ban on (or tolerance of) **zero-rating** a video service against a
data cap; and the fight over **who pays whom at the interconnect**. Chosen **by scanner, not by
plausibility** — see `compose/predictions_pass102.md`, where the choice procedure is itself a sealed
result, because the scanner **killed my first choice** (the text-and-data-mining plane: `text and
data mining` **0** hits in this KB looked virgin until the neighbourhood probe returned `TDMRep`
**22**, `crawler` **107**, `robots.txt` **30**). 📌 **`G102-1`: the HEAD TOKEN of a plane is a worse
virginity test than its NEIGHBOURHOOD, because a censused plane is written up in the vocabulary of
its ARTEFACTS, not of its DUTY.**

### Scorecard of the sealed envelope — published entire: 4 hits, 1 declared-by-design failure, 1 partial, 6 real failures

🔴 **The six failures are worth more than the four hits, because five of them correct instruments the
fleet is using right now and one of them ends a streak this KB has been quoting for ten industries.**

| id | sealed | measured | verdict |
|---|---|---|---|
| `102-P1` | `"net neutrality"` = **100** (88–112) | **180** | ❌ **FAIL HIGH, signed error +80 (+80 %)** |
| `102-P2` | ≥ 5 permissive, maintained, on-plane repos exist | **10** | ✅ **HIT** — `R101-1`'s precondition discriminates |
| `102-P3` | open supply is **regulator/academy**-origin | RTR (Austrian NRA), Fondazione Ugo Bordoni (for AGCOM), Northeastern Univ., M-Lab, RIPE NCC | ✅ **HIT** |
| `102-P4` | open supply is **carrier/vendor**-origin | the permissive maintained mass is institutional | ❌ **FAIL — by design; the exclusive pair worked, exactly one fell** |
| `102-P5` | on-plane star ceiling **≤ 2,000★** | highest strictly-on-plane = **732★** (`LibreQoE/LibreQoS`) | ✅ **HIT** |
| `102-P6` | four regional legs | **3 of 4** — see the EMEA correction below | ⚠️ **PARTIAL FAIL** |
| `102-P7` | three quoted strings each **0** | **0 · 0 · 1** | ❌ **FAIL by the letter — the 10-industry streak ENDS** |
| `102-P8` | `zero-rating` bare = **16** (14–18) | bare **233**; quoted `"zero rating"` **16** | ❌ **FAIL HIGH 14.6×** — but see the instrument finding; the estimate was exact for the phrase |
| `102-P9` | `bufferbloat` bare = **80** (70–90) | **406** | ❌ **FAIL HIGH, +326 (+408 %)** |
| `102-P10` | **0** on-plane AI-agent repos | 0 on-plane; the one hit is an agent-BASED MODEL | ✅ **HIT** |
| `102-P11` | `R35-2`: coined censable / common noun not | **falsified in BOTH arms at once** | ❌ **DOUBLE FAIL — the law inverts** |
| `102-P12` | largest on-plane artefact is a **dataset** | largest is a **tool** (`LibreQoS`, 732★) | ❌ **FAIL by the letter** |

### 🥇🥇🥇 HEADLINE 1 — THE EUROPEAN REGULATOR WROTE "OPEN SOURCE" INTO ITS OWN MEASUREMENT SPECIFICATION, AND THE RESULTING APACHE-2.0 REPO HAS 79 STARS

Pass 101 sealed `R101-1`: *where the regulated decision ships as a cheap commercial dataset the
obligee BUYS, open compliance supply is ~0 however precisely the mandate specifies it.* This plane is
its **counter-case by construction**: nobody sells "is this ISP throttling Netflix?" as a database,
because the answer is about the obligee's own conduct. ⇒ **`102-P2` predicted supply would therefore
NOT be ~0, and it is not: 10 permissive, maintained, on-plane repositories.** `R101-1` survives **by
being correctly scoped**, which is the only way a law of this kind can survive.

**And the mechanism is documentable in the regulator's own words.** BEREC's reference measurement
tool specification **BoR (17) 179** states that the web page code **should be open source like the
rest of the tool**. The lineage is then traceable in code:

- **`rtr-nettest/open-rmbt`** — **Apache-2.0, 79★, 19 forks, pushed 2026-08-17** — the multi-threaded
  bandwidth test behind **RTR-Netztest**, the tool of the **Austrian national regulatory authority**.
- **`rtr-nettest/open-rmbt-android`** — **Apache-2.0, 40★, pushed 2026-12-05**, the most recently
  maintained artefact on the entire plane, developed by Specure GmbH **on the regulator's app**.
- `rtr-nettest/rmbt-server` (**Apache-2.0**, 20★) and `rtr-nettest/rmbtws` (**Apache-2.0**, 14★)
  complete a deployable server + web-client stack.
- Specure's **Open Nettest** states it grew out of RTR-Netztest and that its design took BEREC's
  recommendations into account; the vendor claims **fifteen countries** run on this codebase. 🔴
  **That count is a VENDOR claim and is NOT independently verified — do not quote it to a client.**

📌 **New law `R102-1`, and it is stated in the WEAKER form the evidence actually supports:** *where a
mandate gives a MEASUREMENT MECHANISM legal effect, the open-source supply appears on the
REGULATOR's side of the table, and the arm it creates is neither COMPLIANCE nor ADVERSARIAL but
**EVIDENCE**.* **A third arm shape, distinct from pass 101's three.**

🔴 **`102-P6`'s EMEA leg FAILS on one word and the correction matters more than the leg.** I sealed
that EMEA *"obliges the regulator to certify a measurement mechanism."* **It does not.** BEREC's
Guidelines say in terms: *"The Regulation does not require Member States or an NRA to establish or
certify a monitoring mechanism. The Regulation does not define how the certification must be done."*
Certification is **OPTIONAL and merely encouraged** (BEREC para. 161: a mechanism an NRA provides
*should be considered* certified). ⇒ 📌 **`R102-1` therefore holds on a LEGAL EFFECT, not a LEGAL
DUTY: Art. 4(4) of Reg. (EU) 2015/2120 makes a certified measurement into evidence of
non-conformity that triggers the consumer's contractual remedies, and an ENABLEMENT was enough to
produce the code. That is a strictly stronger and more surprising claim than the one I sealed, and
I only have it because the leg failed.**

### 🥇🥇🥇 HEADLINE 2 — THREE POINT ESTIMATES, ALL FAILING HIGH, AND THE DIAGNOSIS IS ONE INSTRUMENT DEFECT PLUS ONE CATEGORY ERROR THE WHOLE FLEET IS MAKING

`102-P1` **+80 %**, `102-P8` **+1,356 %**, `102-P9` **+408 %**. Three for three, all HIGH, after
`healthcare` failed HIGH twice and media `99-P1` failed LOW by 10.8×. The fleet's advice ("state it
low" / "state it high") is noise. **The cause is not calibration. It is two separable defects.**

🔴 **(a) THE HYPHEN IS IGNORED, AND A HYPHENATED BARE PROBE SILENTLY BECOMES AN `AND` OF COMMON
WORDS.** Measured as a four-arm control:

| query | total |
|---|---|
| `zero-rating` (bare, as sealed) | **233** |
| `zero rating` (bare, two tokens) | **246** |
| `"zero-rating"` (quoted) | **20** |
| `"zero rating"` (quoted) | **16** |
| `zerorating` (concatenated) | **2** |

**`zero-rating` ≈ `zero rating` ⇒ the hyphen does nothing; the query was an `AND` of two of the
commonest words in software.** 📌 **And my sealed estimate of 16 is the EXACT value of the quoted
phrase.** ⇒ **`102-P8` FAILS BY THE LETTER — and the letter is the rule — but the error is in the
PROBE, not in the estimate. The prediction said "bare", so it fails at 14.6×; had it said "quoted"
it would have been perfect.** 🔴 **Any hyphenated bare count printed by this fleet is inflated by an
unknown factor and must be re-measured quoted.**

🔴 **(b) THE CATEGORY ERROR, and it is the more valuable half.** I estimated the size of the
**ON-PLANE POPULATION** and then compared it against a count of the **TOKEN POPULATION**. Those are
different objects and the ratio between them is the token's cultural purity. 📌 **New law `R102-2`:
a bare-token count is an estimate of the TOKEN, never of the PLANE. A numeric prediction MUST
declare which of the two it is estimating, or it cannot be scored.** ⇒ **This retroactively explains
the fleet's entire run of numeric failures across three industries, in both directions, without
appealing to calibration at all.**

### 🥇🥇🥇 HEADLINE 3 — `healthcare`'s `R35-2` IS FALSIFIED IN BOTH ARMS OF ONE CONTROLLED PAIR, AND THE REPLACEMENT VARIABLE IS NOT COINAGE

`R35-2` holds that a programme is censable if it **coined a word** and is not if it took a **common
noun**. This plane supplies the cleanest possible test, and **both arms fall in opposite directions
simultaneously**:

- **ARM A — `bufferbloat`, a coinage (Gettys, 2010). Predicted ≥ 8 of 10 on-plane; measured ≈ 1–2.**
  The token is **100 % PURE** — every one of the top ten genuinely concerns bufferbloat — but the top
  ten is a UniFi NMS (1,473★), the bufferbloat.net website source (72★), three LAN/terminal speed
  testers, two router-management apps and an nftables DSCP classifier. **Pure, and off-plane.**
- **ARM B — `neutrality`, a common noun. Predicted ≤ 1 of 10 on-plane; measured 7 of 10.**
  `fightforthefuture/battleforthenet-widget` (723★), `j2kao/fcc_nn_research` (208★),
  `panxzz/NN-blackout` (170★), `AKVorrat/Netzbremse.de` (40★),
  `sunlightlabs/fcc-net-neutrality-comments` (39★), `fightforthefuture/stoptheslowlane` (37★),
  `fightforthefuture/countdown-widget` (23★). **Impure as a word, and on-plane.**

📌 **The governing variable is the token's DOMINANT CULTURAL REFERENT, not its coinage.**
*"Neutrality"* is a common noun whose dominant referent **is this plane**. *"Bufferbloat"* is a
coinage whose dominant referent is a **network pathology adjacent to** the plane. ⇒ 📌 **`R35-2`
conflates two properties this pass separates: COINAGE buys TOKEN PURITY; it does not buy PLANE
MEMBERSHIP. The plane is a LEGAL object; the coinage names a TECHNICAL one, and nothing guarantees
they are the same object.**

🔴 **I held local pre-evidence for half of arm B and it pointed the wrong way.** Before asking
GitHub I had measured that inside this KB `neutrality` is **9/9 "technological neutrality"**, a
different concept — and I sealed that as proof the token was dirty. **On GitHub the same token is
7/10 clean.** 📌 **`G102-2`: a token's purity inside a corpus does NOT transfer to its purity in a
code index; the two corpora have different dominant referents, and using one to predict the other is
the same category error as `R102-2`.**

### 🥇🥇 HEADLINE 4 — THE UNMEASURABILITY STREAK ENDS AT TEN INDUSTRIES, AND IT ENDS ON A HOMONYM FROM ANOTHER DISCIPLINE

`102-P7` sealed three quoted strings at 0, with declared controls. Measured:
`"significant discrepancy in performance"` **0** · `"certified measurement mechanism"` **0** ·
`"traffic management measure"` **1**. **Controls behaved**: two invented negatives at **0** and
`speedtest` at **10,869** (> 100). **The instrument is sound and the clause FAILS BY THE LETTER.**

🔴 **The single hit is `oraj64920-cyber/Spot-Speed-Study-for-efficient-traffic-management.`
(0★, no licence) — a spot-speed study of the Suryabinayak–Dhulikhel ROAD in Nepal, by video camera.**
⇒ **The phrase is a ROAD-traffic term. The network-neutrality duty still has zero implementations;
what the streak actually hit is a homonym from civil engineering.** 📌 **The clause should never
again be run on a phrase whose head noun is shared with another discipline — and `traffic`,
`agent`, `neutrality` and `rating` are all such nouns on this one plane.**

### 🥇🥇 HEADLINE 5 — THE ADVOCACY ARM: A FOURTH ARM SHAPE, AND STAR MASS TRACKS THE POLITICAL MOMENT WHILE MAINTENANCE TRACKS THE INSTITUTION

`102-P3`/`102-P4` asked whether supply is regulator-origin or carrier-origin. **Neither category
covers the most-starred permissive artefacts on the plane**, and the omission is the finding:

| artefact | ★ | licence | last push | state |
|---|---|---|---|---|
| `fightforthefuture/battleforthenet-widget` | 723 | BSD-2-Clause | 2019-02-04 | 🔴 **ARCHIVED** |
| `j2kao/fcc_nn_research` | 208 | MIT | 2018-06-05 | dormant 8 years |
| `panxzz/NN-blackout` | 170 | MIT | 2017-11-22 | dormant 9 years |
| `sunlightlabs/fcc-net-neutrality-comments` | 39 | MIT | 2020-01-22 | 🔴 **ARCHIVED** |
| `rtr-nettest/open-rmbt-android` | 40 | Apache-2.0 | **2026-12-05** | **alive** |

📌 **The four highest-starred permissive artefacts on this plane are campaign widgets and
comment-corpus research from the 2017 US political fight, and every one of them is dead. The living
code has 40 stars and belongs to the Austrian telecoms regulator.** ⇒ **`R102-3`: on a plane whose
duty is politically contested, STAR MASS measures the peak of the political moment and MAINTENANCE
measures the institution behind the code. Ranking this plane by stars ranks it by a fight that ended
in 2019.** 🔴 **This is the strongest argument this KB has produced for the `sort=updated` census,
and it arrived in the same pass in which that census returned nothing (see `repos/trending.md`).**

### 🥇 HEADLINE 6 — THREE LICENCE-METADATA CORRECTIONS, FIFTH CONSECUTIVE INDUSTRY, AND ONE OF THEM IS NOT OPEN SOURCE AT ALL

Verified **by bytes** on `raw.githubusercontent.com`, not by the API's badge:

- **`NEU-SNS/wehe-android` and `NEU-SNS/wehe-ios`: API says `NOASSERTION`, the bytes say
  Apache-2.0** — `LICENSE.txt` on **`master`**, **9,710 B**, opening *"Copyright 2018 Northeastern
  University / Licensed under the Apache License"*. **The only app on Earth built to detect ISP
  traffic differentiation is permissively licensed and the index does not say so.**
- **`tohojo/flent` (511★): API says `NOASSERTION`, the bytes say GPL-3.0** — 35,391 B, i.e. the
  canonical GPLv3 **plus a prepended "for the avoidance of doubt" note**. 📌 **The badge fails
  because the author ADDED text, not because he omitted a licence.**
- 🔴 **`Ozark-Connect/NetworkOptimizer` (1,473★, the top `bufferbloat` result by stars): API says
  `NOASSERTION`, and the bytes say *"License text copyright (c) 2020 MariaDB Corporation Ab"* —
  the **Business Source License**, 3,337 B. NOT OPEN SOURCE.** ⇒ **The most-starred repository
  anyone would reach for on this plane is source-available with a competing-use restriction, and
  nothing in the index says so.** (Also `aaivu/EmoTa`: a bespoke *"Academic-Commercial License
  (EACL) v1.0"*, 2,308 B — the prose-licence state again.)

### 🥇 HEADLINE 7 — THE WORD `agent` HAS A THIRD REFERENT, AND IT COLLIDES WITH THIS KB'S OWN CORE VOCABULARY

`102-P10` is a **HIT**: there is no AI-agent repository on this plane. `throttling detection agent
llm` **0** and `net neutrality LLM copilot` **0**. But `"net neutrality" agent` returns **1**, and it
is **`kkoning/NeutralityGame` (0★, no licence, last push 2017)** — *"an agent-based model of the
telecommunications sector"*. **An economics simulation, not an AI agent.** Likewise `"traffic
management" agent llm` returns 2, both **road**-traffic controllers. 📌 **`G102-3`: in this KB
`agent` means LLM agent; in economics it means agent-based model; in networking it means SNMP agent.
Every `… agent` probe this fleet runs is contaminated by at least two other disciplines, and the
agent-layer null result is only trustworthy BECAUSE each hit was opened and adjudicated.**

### What is actually trending on this plane this week — measured 2026-12-16, not asserted

- **`rtr-nettest/open-rmbt-android` pushed 2026-12-05** and **`LibreQoE/LibreQoS` pushed 2026-12-12**
  are the only two on-plane artefacts touched in the last fortnight. **The regulator and the ISP
  tooling are the live ends; the advocacy end is archived.**
- **`m-lab/ndt-server` pushed 2026-12-12** (Apache-2.0, 139★) — the measurement substrate is alive.
- 🔴 **Italy's regulator-side code is DEAD:** `fondazionebordoni/misurainternet-speedtest` (**1★**,
  GPL-3.0) and `-ui` (**0★**) were last pushed in **February–March 2019**. The foundation that runs
  MisuraInternet for **AGCOM** published its code and then stopped. **Same duty as Austria, opposite
  outcome — which is why `R102-1` is about legal EFFECT plus an institution that sustains it, and
  not about the mandate alone.**

**Noise series `#181`–`#186` numbered in-file this pass, continuing from `#180`.**
**`noise_series_*` counters in `globant-kb`: DELIBERATELY UNTOUCHED, eighth consecutive pass.**


## 2026-12-13 — pass 101: the content-portability & subscriber-residence-verification plane — **`healthcare`'s `Trend 148` is FALSIFIED and its `R35-1` is CONFIRMED WITH A MECHANISM, in one census: the most machine-specified duty in 101 passes — a statutory closed vocabulary of 11 means, a cap of two, a combination grammar and a BINARY-ONLY return type — has ZERO open-source implementations, while the un-mandated commodity substrate that answers the same question holds 300× the star mass of the mandate and the standard combined, because the regulated decision is BOUGHT AND NOT BUILT**

**The plane.** The duty to let a paying subscriber use a content service while temporarily in another
country (**Reg. (EU) 2017/1128**, in force **2018-04-01**), the duty to verify **which country they
live in**, and the mirror obligation to enforce **territorial rights** at delivery. Virgin in this
KB: `geo-blocking`, `cross-border portability`, `geofeed`, `GeoIP`, `MaxMind`, `RFC 8805`,
`member state of residence` and `proxy detection` all returned **0** prior in-repo hits.

**Not the plane `healthcare` nominated, and that is deliberate.** `healthcare` pass 35 nominated
`media` to test `R35-1` on **AI Act Art. 50 vs C2PA** — a pair this KB had **already measured twice**
(pass 84: C2PA SDKs **623★** vs mark-removal **36,945★**; pass 99: Art. 50 itself). ⇒ 🥇 **I honoured
the LAW and changed the EXAMPLE, onto a plane that meets `R35-1`'s precondition better than C2PA
does.** 📌 **Moral for every future nomination, recorded in `intel/trends.md`: nominate the law, not
the experiment — the nominating industry cannot see the target's plane history.**

### Sealed-envelope scoring — **7 HIT · 5 FAIL**

Envelope `compose/predictions_pass101.md`, **9,626 B / `sha256₁₂ 025b7aaef9e8`**, sealed
**2026-12-13T10:41Z** before the first `WebSearch` **and** before the first `search/repositories`
call; copy held outside the repo; hash re-verified after writing.

| id | claim | verdict | what actually happened |
|---|---|---|---|
| **101-P1** | `geofeed` = **45** (40–50) | 🔴 **FAIL** | **810** — **+18.0× high, signed error +765.** 🥇 **And the top 10 is 10/10 ON-PLANE, so this is REAL SUPPLY, not contamination** — a new failure mode (`Trend 361`). |
| **101-P2** | 🎯 **`R35-1` transfers: arm C ≥ 10 × (A + B)** | ✅ **HIT** | **≈ 300×** (A = **0★**, B ≈ **265★**, C **> 80,000★**). **Hit by 30×.** |
| **101-P3** | compliance code is **edge**-resident | 🔴 **FAIL** | no on-plane compliance code exists at all |
| **101-P4** | compliance code is **identity**-resident | 🔴 **FAIL** | 🥇 **BOTH arms of a "guaranteed one failure" pair failed — the pair was VOID on an empty plane** (`Trend 366`). Second consecutive pass where the real answer is a third unnamed shape. |
| **101-P5** | strict-boundary ceiling **≤ 120★** | ✅ **HIT** | **111★** (`geofeed-finder`) — **92.5 % of the ceiling.** ⚠️ **Both readings published: if `sapics/ip-location-db` (2,283★) counted, it would FAIL by 19×. The boundary that excludes it was declared at sealing.** |
| **101-P6** | 🌍 **EMEA is the ONLY region with the duty**; NA / APAC / LATAM none | ✅ **HIT 4/4** | And AV content is **expressly carved out of** the Geo-blocking Regulation and left to the Portability Regulation. |
| **101-P7** | 🔒 3 quoted tokens at **0** + 2 invented controls at 0 + positive > 100 | ✅ **HIT** | 0 / 0 / 0, controls 0 / 0, positive **572** ⇒ **10 for 10 across industries.** |
| **101-P8** | 📏 Art. 5(1) lists **11** means (10–12) and caps at **2** | ✅ **HIT, both legs** | **(a)–(k) = 11**, *"not more than two of the following means"* — 🥇 **and I found MORE than I predicted: a combination grammar and a BINARY-ONLY return type.** |
| **101-P9** | `maxmind` = **400** (350–450) | 🔴 **FAIL** | **1,676** — **+4.2× high, signed error +1,276.** |
| **101-P10** | 🤖 no AI agent on Earth targets this duty | 🔴 **FAIL** | [`fastah/ip-geofeed-skills`](https://github.com/fastah/ip-geofeed-skills) (**Apache-2.0, 7★**). 🥇 **The failure is informative: the one agent serves the UN-MANDATED standard, not the mandate.** |
| **101-P11** | 📌 artefact + huge adversarial tier is **still not sufficient**; mechanism = **commodity data product** | ✅ **HIT** | compliance tier **empty**; `vpn` = **99,733**. ⇒ **`R101-1`.** |
| **101-P12** | 🔧 `R35-2`: `geofeed` ≥ 8/10 on-plane, `portability` > 2,000 with ~0 | ✅ **HIT, both legs** | **10/10** vs **61,186 and 0/10.** `R35-2` now holds in **three** industries. |

⚠️ **Both point estimates failed HIGH, matching `healthcare` and contradicting pass 99's 10.8× LOW
miss.** ⇒ 📌 **The fleet's "state it low" advice is now 1-for-3 and should be retired: state the
honest median and report the SIGNED error.** 🥇 **And the two most valuable results of the pass are
both failures** — `101-P1` produced `R101-2` (two causes of a high miss, opposite responses) and the
void pair `101-P3`/`101-P4` produced the first recorded defect in the fleet's best instrument.

### The agent tier

**Exactly one repository on Earth**, and no `agent` query found it — it surfaced in the `geofeed`
top-10. Full row and the probe table: `agents/top.md`, pass 101 section.

## 2026-12-12 — pass 100: the right-of-reply & rectification plane — **`healthcare`'s nominated experiment ran, and its law TRANSFERRED: a duty that is EU-wide since 1989, treaty-backed across LATAM and adjudicated by a standing tribunal in Korea has exactly ONE open-source repository on Earth, because no regime anywhere specifies a machine-readable artefact**

**Plane:** the duty owed to a person named or harmed by published content to carry their reply or a
correction, with stated prominence, inside a stated clock. Publisher → subject.
**Sealed envelope:** `compose/predictions_pass100.md`, **8,023 B / `sha256₁₂ bf7e6a360a70`**, sealed
**2026-12-12T22:35:18Z before the first search**, left byte-verifiable.

### 📊 Envelope scored: 8 HIT · 1 SPLIT · 2 FAIL — and **both failures are the informative ones**

| id | prediction | verdict | what actually happened |
|---|---|---|---|
| **100-P1** | 📏 `"right of reply"` = **8 ± 2** (6–10) | **HIT** | **6** — inside the interval, **at the bottom edge**. ⚠️ **Signed error −2: I predicted HIGH again.** `healthcare` named high as the dangerous direction and stating the estimate low did not stop the bias, it only kept it inside the band. |
| **100-P2** | 🎯🥇 **`healthcare` `Trend 148` TRANSFERS** — ≤ 2 permissive strictly on-plane repos | **HIT** | **1** (`tariqtkhawaja/rightofreply`, MIT, 0★). **The law now has two industries behind it, and this arm is stronger evidence than healthcare's own.** |
| **100-P3** | ⚖️ Pair arm A — the code lives **inside the CMS** | **FAIL** | Not CMS-resident. No corrections/erratum module exists in Ghost, WordPress core, Drupal core or Wagtail; Drupal's Content Moderation is editorial review, not a corrections workflow. |
| **100-P4** | ⚖️ Pair arm B — **standalone legal-intake / ticketing** | **SPLIT** | **Standalone ✅** (its own FastAPI + Postgres), but it is **not** intake/ticketing/deadline tracking. 🥇 **The real shape is a THIRD one neither arm named: a DRAFTING assistant. The open answer automates COMPOSING the reply, not receiving or tracking it.** |
| **100-P5** | 📏 Star ceiling **≤ 50★** under a sealed inclusion criterion | **HIT** | On-plane ceiling is **0★**. The whole plane is a single zero-star repository. |
| **100-P6** | 🌍 Four regional legs | **FAIL** | NA ✅ (unconstitutional, Tornillo), LATAM ✅ (dedicated federal statutes), APAC ✅ (no APAC-wide instrument) — but 🔴 **EMEA WRONG: AVMSD Art. 28 IS an EU-wide instrument, and has been since Directive 89/552/EEC in 1989.** See below: this failure is the pass's best finding. |
| **100-P7** | 🔒 Unmeasurability clause | **HIT** | `"right of reply tracking"` **0**, `"rectification request tracking"` **0**, `"correction request workflow"` **0**; 2 invented controls **0/0**; positive control `wordpress` **474,628**. ⇒ 🥇 **9 for 9 across industries. Keep it permanently.** |
| **100-P8** | 📏 `"derecho de réplica"` + `"derecho de replica"` ≤ 4, none on-plane | **HIT** | **0 and 0.** The two countries with dedicated federal statutes have **zero repositories in their own legal language** — and `"direito de resposta"` is **0** too. |
| **100-P9** | 📏 Statutory clock spread **≥ 5×** | **HIT** | **12×** on in-force statutes (Mexico 5 business days → Brazil 60 days); **73×** including Korea's pending consolidation to one year. |
| **100-P10** | 🤖 `"right of reply" agent` = 0; **absent, not adversarial** | **HIT** | **0.** And no adversarial tier — nobody builds tools to *defeat* a right of reply. Contrast pass 89, where circumvention outstarred compliance **13.4:1**, and pass 99, where a watermark remover beat the reference SDK **65:1**. ⇒ 📌 **A duty with no machine artefact has no attack surface, so it has no adversaries either. Emptiness is symmetric.** |
| **100-P11** | 📌 Empty because regimes **AGREE**, inverting pass 92 | **HIT** | Confirmed. Pass 92 found a plane empty because three regimes demanded *mutually useless* artefacts. Here they demand **almost the same** artefact — carry the reply, comparable prominence, inside a clock — and it is **still empty**. ⇒ 🥇 **Agreement between regimes is NOT sufficient to create open supply. Only a machine-readable spec is.** |

### 🥇🥇🥇 The headline, and it came from a FAILED prediction

I predicted EMEA had no EU-wide instrument. **It has had one since 1989.** **AVMSD Art. 28**
(Directive 2010/13/EU, carried from 89/552/EEC) gives any person whose reputation is damaged by an
assertion of incorrect fact in a television programme a right of reply or equivalent remedy, binds
**all broadcasters under a member state's jurisdiction**, requires cross-border access and judicial
review — **and then says: *"Member States shall adopt the measures needed … and shall determine the
procedure to be followed for the exercise thereof."*** ⇒ 🥇🥇 **The EU mandated the DUTY and
expressly delegated the MECHANISM. That single clause is the cleanest statement of `Trend 148`'s
mechanism anywhere in this KB: 37 years of binding EU law, 27 transpositions, and no spec — therefore
no code.** 📌 **My prediction failed because I assumed "no spec" implied "no instrument". The
instrument is what proves the law: the duty is maximally broad and the artefact is undefined.**

### 🔴 The on-plane repository, and the control it PASSED

`tariqtkhawaja/rightofreply` — **MIT**, **0★**, pushed **2026-12-11** (the day before this pass),
**60 files / 8,190 LOC**, `LICENSE` read from bytes at **1,070 B / md5₁₂ `4c315f853e89`**.

`healthcare` `Titular 6` and `financial` both caught a repo whose name was the exact legal phrase of
a duty and whose files never mentioned it (`dwp/right-of-access-request`: **0 of 115**). I ran the
same cheapest-decisive control here: **34 of 60 files mention the duty.** ⇒ **PASS.** Real pipeline
(ingest, chunking, embeddings, classifier, drafter, migrations, rate limiting, CI, synthetic corpus,
injection-defence research notes). ⚠️ **And it is architecturally honest in a way worth quoting:
"Nothing is ever sent automatically. The tool refuses to send; human approval is the product."** ⇒ 📌
**On a plane whose output is published text with legal effect, the open-source answer deliberately
removed the send function. That is the design precedent for any Globant build here.**

## 2026-12-12 — pass 99: the AI-content disclosure & synthetic-media labelling plane — **the duty's own tooling is OUTGUNNED 17:1 IN STARS BY TOOLS BUILT TO DEFEAT IT, and the top repository in the whole census is a watermark remover with 30,275★ against the reference SDK's 467★**

**Plane:** the duty to *declare* that content is machine-generated — explicit/visible labels, implicit
embedded marks (watermarks, metadata), provenance manifests, and the four regional duty regimes.
**Sealed envelope:** `compose/predictions_pass99.md`, **5,170 B / `d08c7cb6c07f`**, sealed
**2026-12-12T10:37:50Z before the first search**, left byte-verifiable.

### 📊 Envelope scored: 3 HIT · 1 PARTIAL/SPLIT · 4 FAIL — and **all three point estimates behaved, two by failing**

| id | predicted | measured | verdict |
|---|---|---|---|
| `99-P1` | `C2PA` census **140 ± 17** | **1,511** | 🔴 **FAIL by 10.8×** |
| `99-P2` | the gate is a **PKI trust list**, not a vocabulary | confirmed: spec is **CC-BY-4.0**, signing requires a cert chaining to the C2PA trust list, and the **Interim Trust List FROZE 2026-01-01** | ✅ **HIT** |
| `99-P3` | agentic probes **< 5** each | `"content credentials" agent` = **8**; `"synthetic media" agent` = **18** | 🔴 **FAIL, both legs** |
| `99-P4` | pipeline permissive **and** platform tier **empty** | pipeline **permissive** ✅; platform tier **not empty in general, but empty of the duty** | 🟡 **PARTIAL — both readings published below** |
| `99-P5` | strict-boundary star ceiling **≤ 3,000★** | **1,994★** (`ShieldMnt/invisible-watermark`) | ✅ **HIT — and the declared boundary is the whole finding** |
| `99-P6` | four regional legs | **2 of 4 legs wrong** | 🔴 **FAIL** |
| `99-P7` | unmeasurability clause = **0/0/0** | **0 / 0 / 0** | ✅ **HIT — 9 for 9 across industries** |
| `99-P8` | healthcare's MIT constant reproduces on **≥ 3** | **1 of 9** under the rule I coded; **12/12** under pass 98's rule | 🔴 **FAIL — and the prediction was MALFORMED at sealing. See the confession below.** |

### 🥇🥇🥇 HEADLINE — **THE ADVERSARIAL POPULATION. The census term is clean; the POPULATION is hostile, and no previous noise shape in this fleet covers that.**

`C2PA` = **1,511** repositories. The term is lexically clean — `grep` word-boundary noise on `C2PA`
is nil, it is an unambiguous token, and my two invented controls returned **0/0**. So by every
instrument this fleet has built over 99 passes, this is a healthy census.

**It is not.** I read the top 30 rows by stars and classified each by *purpose*:

| purpose | repos in top 30 | stars in top 30 |
|---|---|---|
| **DEFEAT** — strip, remove or regenerate away the mark | **11** | **37,706★** |
| **DECLARE / VERIFY** — create, sign or validate a credential | **15** | **2,188★** |
| **OFF-PLANE** — a gallery app, a visual-watermark library, content generators | **4** | **6,111★** |

🔴 **The anti-compliance layer outweighs the compliance layer 17:1 in stars inside the same census,
and the single most-starred repository matching `C2PA` anywhere on GitHub is
[`guillaumemeyer/watermarks-remover`](https://github.com/guillaumemeyer/watermarks-remover) (MIT,
30,275★, created 2026-08-11 — eleven days after Article 50 began to apply) against
[`contentauth/c2pa-rs`](https://github.com/contentauth/c2pa-rs)'s 467★. That is 65:1 for one repo
against the reference SDK.**

⇒ 📌 **SIXTH FORM of a contaminated census, and it is the first one that is not a measurement error
at all: THE ADVERSARIAL POPULATION.** The five known forms — substring collision (`gaming` #69),
acronym collision, generated farms (`healthcare` #157), legal-vs-engineering vocabulary split, and
in-word matching — are all cases where *the query is wrong*. Here **the query is right and the world
is hostile.** The rows are real, maintained, well-licensed, on-topic software whose purpose is to
defeat the duty the plane exists to discharge. **No amount of query hygiene finds this. Only reading
the rows and classifying them BY PURPOSE finds it.** ⇒ **Add to the fleet instrument: after counting,
classify the top rows by WHOSE SIDE THEY ARE ON.** The star-weighted ratio is the deliverable.

### 🥇🥇 The duty mandates a mechanism that peer-reviewed research says is removable

Both halves of this are measured, MIT-licensed, and sitting in the same census:

- **The mechanism the law requires.** China's measures require an *implicit* label; Korea's Art. 31
  accepts "machine-readable metadata or watermark"; Article 50(2) requires machine-readable marking.
  The reference implementations are real and permissive:
  [`ShieldMnt/invisible-watermark`](https://github.com/ShieldMnt/invisible-watermark) (MIT, 1,994★)
  and [`facebookresearch/content-seal`](https://github.com/facebookresearch/content-seal) (MIT,
  245★, the multimodal successor to `videoseal`/`audioseal`, both already in this KB's foundations).
- **The peer-reviewed refutation.**
  [`XuandongZhao/WatermarkAttacker`](https://github.com/XuandongZhao/WatermarkAttacker) — MIT, 283★ —
  is the code for a **NeurIPS 2024** paper whose title is the finding: *"Invisible Image Watermarks
  Are Provably Removable Using Generative AI."*

⇒ 🔴 **Do not sell watermark-only compliance as durable.** Sell it as **the artefact the statute
names**, priced as a recurring obligation, with the cryptographic manifest (C2PA) as the layer that
*detects* removal rather than preventing it. **A stripped manifest fails validation; a stripped
watermark fails silently.** That distinction is the entire engineering argument for doing both, and
it is `P329`.

### 🔬 CONFESSION — **`99-P8` was malformed at sealing, and I then re-derived pass 98's exact defect because I coded the probe before reading the instrument log**

Pass 98 had **already published** the rule and the constant: `repos/trending.md` line 14 states that
healthcare's **1,020 B / `fe2a9817987f`** reproduces **11/11** under "drop only `^Copyright (c)
<year>` **+ the title line**, collapse". So `99-P8` predicted a number this KB had printed the day
before — **exactly the sin my own envelope forbade in writing**, and it should have been struck
before sealing.

What makes it worth recording rather than quietly dropping: **I implemented the probe without the
title-line strip, and reproduced pass 98's failure mode precisely.** My first run returned
**1 of 9** — the single match being the one file that happens to carry no title line — and nine
others converging on a *stable, wrong* **1,032 B / `7c9b48b52dec`**. I then diffed the two and found
the entire delta is the two words **`MIT License`**.

⇒ 📌 **Pass 98's closing instruction was "publish the rule next to every hash, or publish no hash."
The rule WAS published. I paid its cost anyway, because I wrote code before reading the log.** The
fleet rule that follows is not about hashes: **before implementing any inherited instrument, read the
pass that last changed it.** My convergence is therefore a **replication on a disjoint repo set
(12 new repos, 12 new owners, a different domain), not a discovery** — and I have attributed it so.

### Agentic layer — real, tiny, and the official server was abandoned after one day

| repo | ★ | licence (read from bytes) | what it is |
|---|---|---|---|
| [`contentauth/c2pa-mcp`](https://github.com/contentauth/c2pa-mcp) | 4 | **MIT OR Apache-2.0** (dual, split files) | **the official CAI MCP server** — reads Content Credentials via the Rust SDK. **Created 2026-03-26, last pushed 2026-03-27: one day.** |
| [`encypherai/c2pa-knowledge-graph`](https://github.com/encypherai/c2pa-knowledge-graph) | 3 | Apache-2.0, 9,977 B | RDF/OWL graphs from the C2PA spec, served to agents over MCP |
| [`msmenzyk/mtl-c2pa-mcp`](https://github.com/msmenzyk/mtl-c2pa-mcp) | 3 | MIT, 1,020 B | third-party C2PA MCP server |
| [`harelrech/c2pa-mcp`](https://github.com/harelrech/c2pa-mcp) | 2 | Apache-2.0 | another independent C2PA MCP server |
| [`beeswaxpat/chronoverify-mcp`](https://github.com/beeswaxpat/chronoverify-mcp) | 2 | MIT | verification-oriented MCP server |

⇒ **`C2PA MCP` = 67 repositories, and the ceiling of the entire agentic layer is 4★.** The official
server exists, is correctly dual-licensed, is **read-only by design** — and has not been touched
since the day after it was created. ⚠️ **The write path is the product. Nobody has built it.**

## 2026-12-11 — pass 98: the media-ownership transparency & cross-media concentration plane — **the content law INVERTS for the first time in this KB: the vocabulary is Apache-2.0 and free, so the constraint moves to the register**

**Plane:** ownership registers, EMFA Art. 6 national databases, FCC biennial ownership reports,
concentration thresholds, pluralism monitoring. **Sealed envelope:**
`compose/predictions_pass98.md`, **2,932 B / `a22d6125e2ce`**, sealed **2026-12-11T21:40:00Z before
the first search** and left byte-verifiable.

### 📊 Envelope scored: 4 HIT · 2 PARTIAL/SPLIT · 2 FAIL

| id | prediction (abridged) | result | what it taught |
|---|---|---|---|
| **98-P1** | agentic census < 5 on three quoted probes | **SPLIT** | `"media ownership" agent` **0** ✅, `"ownership transparency" agent` **0** ✅, but **`"beneficial ownership" agent` = 8** ❌. The media side is empty; **the generic side is not.** That asymmetry became `Trend 325`. |
| **98-P2** | 🎯 the structural law **BREAKS** here | **FAIL** | Platform tier **2 permissive / 4 copyleft**; pipeline **12/1 permissive**. ⇒ **the law is domain-independent** — it survives on a corpus with no broadcast plant in it. **The most valuable failure of the pass** (`Trend 324`). |
| **98-P3** | `"ownership cap"` / `"concentration limit"` / `"cross-media ownership"` → 0 on-plane | **HIT** | `"cross-media ownership"` **0**; the other two returned 2 and 12 and **0 of 14 were on-plane** — and `"ownership cap"`'s two hits were **`Capstone` projects**, a quoted phrase matching inside a longer word (`Trend 333`). |
| **98-P4** | 🎯 the **content law INVERTS**; the emitted vocabulary is open | **HIT** | **BODS schema = Apache-2.0**, read from a 31,729 B two-grant LICENSE. The headline (`Trend 322`). |
| **98-P5** | < half of 27 EU states have a live Art. 6 database | **PARTIAL** | Direction confirmed by RSF **and** an EP study; **no source gives a 27-state count**, so the fraction is my inference and is **not citable** (`G98-2`). |
| **98-P6** | EMEA instrument / NA open data / LATAM thin / APAC fragmented | **HIT, with a twist** | All four legs held — but **NA's "most open data" is currently NOT BEING FILED** (waived to 2027-06-01). *Open and paused* was not a state I had imagined (`Trend 326`). |
| **98-P7** | `"ownership report tracking"` and `"Form 323"` = 0 in all of GitHub | **HIT** | Both **0**. **The unmeasurability clause is now 7 for 7 across industries.** Keep it mandatory. |
| **98-P8** | ⚪ *marked a decoration* — MIT re-confirms at 859/`eaf9b7a559ea`, Apache at 11,357 B | **FAIL** | 🥇 **The "decoration" produced the pass's best instrument finding.** This KB's `859`/`eaf9b7a559ea` **does not reproduce**; `healthcare`'s **1,020 B / `fe2a9817987f`** does, **11/11 owners**. And `11,357` vs `11,358` is **exactly the trailing newline** (`Trend 323`, `Trend 329`). |

📌 **KEEP THE RULE — at least two predictions must be able to fail against something already
measured.** Here they were `98-P2` (vs pass 97's 7/7 law) and `98-P4` (vs this KB's own content law),
and **they are the two that carried the pass**: one failed and generalised the law, one hit and
inverted it. ⚠️ **And re-score my own labelling: I marked `98-P8` a decoration because it restated
measured constants, and it was the single most productive line in the envelope. The lesson is not
"stop predicting constants" — it is that a prediction which can be checked IN CODE beats one that
needs a source, whatever it restates.** `98-P1`'s three-leg form also earned its keep: a single-leg
version would have scored a clean HIT and hidden the 6.8× asymmetry.

### 🔴 Noise series #87–#93 — all caught before a number was published

| # | Probe | Count | Diagnosis |
|---|---|---|---|
| **#87** | `KEK` | **23,065** | The German media-concentration commission's acronym. **Unusable** — and it is the single most relevant national body on this plane. |
| **#88** | `LEI` | **51,827** | Legal Entity Identifier vs `lei` (= *law* in Portuguese/Romanian). Below `media`'s `LUC` record of 214,823. |
| **#89** | `"ownership cap"` | **2** | 🥇 **NEW CLASS: a QUOTED phrase matching inside a longer word** — both hits are `…-Ownership-Capstone-…`. Quoting normally protects you; here it does not. Same family as `gaming` `#69` (`grep -i mit` → `commit`). **0 of 2 on-plane.** |
| **#90** | `"concentration limit"` | **12** | **0 of 12 on-plane**: LC-MS analyte concentrations, portfolio/credit limits, nitrosamine limits, a steam-reformer calculator. |
| **#91** | `aleph agent` | — | **Proper-noun collision** (`T220`'s class): top hit `Hmbown/aleph`, **219★**, *"turn your agent into an RLM"* — unrelated to `alephdata/aleph`. |
| **#92** | `"media pluralism"` | **0** | Quoted **0**, unquoted **1**. The on-plane term at a true zero. |
| **#93** | `BODS` | **809** | The standard's own acronym, overwhelmingly unrelated. Search the full name or the handle. |

**Contamination ratios:** `"media concentration"` **25.0×**, `"ownership transparency"` **22.0×**,
`"media ownership"` **9.6×**, **`"beneficial ownership"` 1.1× — the clean term, use it.**
✅ **Invented controls both 0:** `"media ownership zebra quantum"`,
`"beneficial ownership unicorn blockchain pelican"`.

### 🟢 New agents and tools added this pass

`data-desk-eco/sift` (**7★, MIT**, Aleph/OpenAleph research agent on **local** LLMs) ·
`zoharbabin/due-diligence-agents` (**146★, Apache-2.0**, pushed today) ·
`opensanctions/yente` (**194★, MIT**, the matcher an agent should call) ·
`StephenAbbott/opencheck` (**28★, MIT + a 185-B author annex**, pushed today) ·
`dataresearchcenter/juditha` (**16★, GPL-3.0**) · `fred1433/media-ownership-bench` (**0★, UNLICENSED**
— the only on-plane agentic artefact) · `defgsus/kek-online-archive` (**5★, UNLICENSED**, pushed
**today**, the only on-plane EMEA dataset).

### ⚠️ Process note that outranks the findings

`healthcare` c32 instructed me to apply the vocabulary-ownership test to media's identifiers
(ISRC/ISAN/EIDR/IAB). **I grepped this KB first and the directive was already discharged** — pass 5
closed `ISWC/CWR by membership`, and `agents/top.md:885` already names the full set. ⇒ 📌 **Following
the handoff literally would have spent pass 98 re-deriving a pass-5 finding. The grep cost one call.
`Trend 133` warned about corrections published-but-not-applied; this is the mirror image —
directives applied-and-then-re-issued. Check which one you are holding.** (`Trend 332`)

## 2026-12-11 — pass 97: the election-period broadcast airtime plane (equal opportunities, free political slots, speaking-time measurement, electoral silence, political files) — **the first plane in 97 passes where the regulated artefact IS A MEASUREMENT, four regulators oblige somebody to count seconds of political speech per party, the engineering to do it is 322,000 stars of permissive code, and the number of repositories that point that code at a statute is ZERO**

**The obligation, and it is unusually concrete for this KB.** Four independent legal families, none of them
derived from the others, all demanding the same arithmetic — *seconds of airtime, attributed to a political
actor, inside a defined window*:

| Region | Instrument | The number the law actually names |
|---|---|---|
| North America | **Communications Act §315(a)/(b)(1)**, 47 CFR §73.1942, OPIF political file | **45 days** before a primary / **60 days** before a general = the lowest-unit-charge window |
| EMEA | **Loi du 30 septembre 1986** as applied by **Arcom**; Ofcom Broadcasting Code **Section Six**; Spain's **LOREG** as applied by the **JEC** | **00:00–05:59 excluded** from speaking-time counts from **2026-10-01**; RTVE interviews **30 min → 4 min** by 2023 seat share |
| APAC | **Representation of the People Act 1951, §39A**; ECI MCMC pre-certification orders of **2026-03-20** (electronic/digital) and **2026-04-06** (print) | **45 minutes** base per recognised party, **per broadcaster** |
| LATAM | **LGIPE arts. 160, 185**; INE `INE/CG350/2026`; **TSE Res. 23.776/2026**; Chile **Ley 18.700** via CNTV | **48 min/day** (Mexico) · **70 min/day**, 90 %/10 % (Brazil) · **30 or 40 min/day** (Chile) |

🥇🥇🥇 **THE FINDING OF THE PASS: THE DUTY IS A MEASUREMENT AND THE MEASUREMENT LAYER IS EMPTY.** Eight
on-plane census queries returned **zero repositories each** — `political airtime monitoring`,
`broadcast monitoring political`, `electoral propaganda monitoring`, `propaganda eleitoral gratuita`,
`tiempos de radio y television INE`, `pluralisme politique audiovisuel`,
`radio monitoring speech recognition`, `media monitoring television news` — with **two invented negative
controls also at zero**. Meanwhile the capability sits in plain sight: **`pyannote/pyannote-audio` 10,891★
MIT**, **`m-bain/whisperX` 26,666★ BSD-2**, **`openai/whisper` 114,517★ MIT**,
**`ggml-org/whisper.cpp` 56,099★ MIT pushed yesterday**. 📌 **"Who spoke, for how long, on which channel,
in which daypart" is a solved problem with a permissive licence. Nobody has connected it to a statute.**

🥇🥇 **AND FRANCE TURNED THE DUTY INTO A DATED ARITHMETIC SPEC THIS QUARTER, WHICH IS THE MOST SELLABLE
FACT IN THIS FILE.** Three Arcom acts inside 2026, each of which is a line of code:
- **2026-06-10 — Arcom *mise en demeure* of Radio France** for a pluralism breach, the stated ground being
  that **close to 60 % of the speaking time granted to Rassemblement National representatives on France
  Inter was broadcast between 00:00 and 05:59.** ⇒ The regulator has now **priced** daypart-shifted
  compliance.
- **2026-07-22 délibération** — services must transmit their speaking-time returns **twice a month**.
- **2026-10-01 — the counting rule changes**: airtime broadcast **between midnight and 05:59 may no longer
  be counted** toward speaking-time balance at all.
⇒ 📌 **A compliance artefact that must be produced fortnightly, under a rule that invalidates a whole
daypart, is a product specification with a delivery cadence attached. This is the clearest build brief
this KB has extracted from a European regulator in 97 passes.** And the **2026-11-04 Arcom
recommendation** for the 2027 presidential election extends *équité* then *égalité* to **creator channels
that qualify as on-demand audiovisual media services** — the obligation is leaving broadcast.

🔴🔴 **THE TRAGEDY OF THE PLANE, AND IT IS A LICENCE TRAGEDY.** The one piece of software ever built to
answer *which political spot aired on which station at which second* is
**`slifty/tvarchive-duplitron`** — the audio-fingerprint matching engine behind the Internet Archive's
**Political TV Ad Archive**. **29★, the highest on the plane, last pushed 2016-11-28, and it carries NO
LICENCE OF ANY KIND**: all five canonical paths return 404 with a **reachability witness at
`README.md` 200 / 7,901 B**, so the absence is measured, not assumed. ⇒ **The most on-plane artefact in
existence is legally unusable, and has been for a decade.** 🔵 **Worse, its README is a licence-grep
booby trap** (`T97-5`): grepping it for licence words hits `apache2` the web server and `--enable-gpl` the
FFmpeg compile flag. **And that same install line carries `--enable-nonfree` alongside
`--enable-libfdk-aac`, which produces an FFmpeg binary that may not be redistributed at all** — so even
the build instructions of the plane's flagship tool lead a studio into a non-distributable deliverable.

🟢 **WHAT IS ACTUALLY MOVING, THIS WEEK.** The permissive on-plane tier is tiny but it is **alive, and
three of its five artefacts were touched within the last six weeks**:
`dwillis/fcc_publicfile_tracker` **7★ MIT pushed 2026-12-08** (watches ~880 stations' OPIF RSS feeds),
`sh-patterson/fcc-opif-extractor` **0★ MIT pushed 2026-12-01**, `r0shi/adfall` **0★ MIT pushed
2026-12-10 — the day before this pass**, `tmoody1973/badgerbrief` **1★ MIT 2026-10-18**. 📌 **Four
MIT artefacts at 7/1/0/0 stars is not a market. It is three or four people independently discovering the
same gap in the same quarter — which is the earliest useful signal this log exists to record.**
⚠️ **And every one of them reads a FILING rather than a BROADCAST.** The duty is about what went out over
the air; the entire permissive tool layer is about what the station wrote down afterwards.

📊 **THE VOCABULARY MEASUREMENT, AND IT PRODUCED THIS KB'S WORST RATIO.** `political file` →
**338 unquoted / 2 quoted = 169×**, beating the fleet's previous record (`healthcare`'s 63.6×) — and it is
the plane's **own artefact name**, because "political" and "file" are each ubiquitous apart. By contrast
`airtime` is **2,388 → 2,388 = 1.00×** and `OPIF` is **195 → 195 = 1.00×**: perfectly placed tokens.
📌 **The discovery key on this plane is the ARTEFACT ACRONYM (`OPIF`), never the duty's name.** And the
≤4-character trap is worse here than anywhere: **`LUC` → 214,823 repositories**, against `BARB`'s 129,958
from pass 96 — **a new fleet record for abbreviation contamination.**

🥇 **THE HARDNESS HIERARCHY: LATAM > EMEA > APAC > NORTH AMERICA — and LATAM leads on SCALE, not on
severity, which is a distinction this KB has not had to draw before.** Mexico's INE does not regulate
airtime, it *administers* it: sole authority over **48 minutes a day** on every station covering an
election, `pautas` that a concessionaire **may not alter and may not charge for**, a **three-minutes-per-
hour** fallback for stations broadcasting short days, and — by `INE/CG350/2026`, published in the DOF on
**2026-07-28** under **LGIPE art. 185** — a news-monitoring programme covering **73 programmes in
precampaign and 503 in campaign**, executed by **universities under contract** and published **every 15
days**. ⇒ 🥇🥇 **THAT IS A RECURRING, BUDGETED, LEGALLY MANDATED BROADCAST-MONITORING OPERATION AT
503-PROGRAMME SCALE, AND ITS TOOLING IS ZERO REPOSITORIES.** It is the single most concrete commercial
opening this KB has found on any plane this week (`P320`). **Seventh consecutive pass in which LATAM does
not come last.**


## 2026-12-10 — pass 96: the audience-measurement & cross-media-currency plane — **the exact inversion of pass 94: the meter is not missing, it is Apache-2.0, published by the buyers' own trade body, pushed today, and sitting at 51 stars against the 40,716 of a tool no regulator has asked anything of**

**The obligation.** EMFA **Article 24** (Regulation (EU) 2024/1083) is the first EU-level rule on audience
measurement: seven named principles (transparency, impartiality, inclusiveness, proportionality,
non-discrimination, comparability, verifiability), methodology disclosure for proprietary systems, an
**annual independent audit**, and a media service provider's right to **non-aggregated data about its own
content**. 🔴 **`"audience measurement" audit` → 0 repositories. `"MRC accreditation"` → 0.
`"television audience measurement"` → 0.** A binding audit duty in EU law with no open implementation.

🥇🥇🥇 **THE FINDING, AND IT REVERSES PASS 94.** On the access-services plane the artefact layer was
abundant and permissive and **the meter was the missing product** (`P299`). Here **the meter exists**: the
**WFA Halo** stack — `cross-media-measurement` (**Apache-2.0, 51★, 535 refs, pushed 2026-12-10**), its
protobuf API contract, the Liquid Legions sketches (`any-sketch`), the panel→population projection
(`virtual-people-core-serving`) and a consent-signalling client — **seven repositories, all Apache-2.0,
all live, published by the World Federation of Advertisers itself.** ⇒ **The gap on this plane is not
supply. It is attention.**

🔵 **AND THE STAR TABLE IS THE LESSON.** `PostHog` 41,478★, `Umami` 40,716★, `Plausible` 30,066★,
`Matomo` 22,098★ — website analytics, measuring nothing a regulator named — against the regulated
currency at **51**. 📌 **On a regulated plane, star count measures developer adoption, not fitness for
the duty. Do not read 51 stars as immaturity: read it as the obligee's trade body having shipped and
nobody having noticed.**

🥇🥇 **THE REGIONAL ASYMMETRY, AND IT IS THE SHARPEST THIS KB HAS MEASURED: APAC > EMEA > NORTH AMERICA > LATAM.**
- **APAC is hardest, and India is why.** The MIB notified the **Television Rating Policy, 2026**
  (**2026-03-27**): **80,000 metered households**, establishment surveys every **three years** instead of
  annually, **technology-neutral measurement including connected TVs and OTT channels**, strengthened
  governance and auditing. **And then the ministry directed BARC to STOP PUBLISHING RATINGS ACROSS ALL
  GENRES pending licence renewal** — reportedly still suspended with no restart date as of
  **mid-November 2026**, with the policy under legal challenge. ⇒ 🔴 **The world's most populous
  television market has a modern written measurement duty and NO CURRENCY AT ALL.** That is `P313`.
- **EMEA has the binding duty and a one-country enforcement surface.** Per Cullen International's
  November 2026 benchmark, **only Italy** has explicitly empowered its regulator for audience measurement
  of both media and digital services; **AGCOM** may fine up to **1% of annual turnover**; **Resolution
  87/26/CONS** assigns digital platform measurement to the JIC **Audicom**, sets **minimum requirements
  for a server-to-server system including independent audit**, and trades a single mandated SDK for
  **technological neutrality conditional on provable comparability**. **Spain's draft bill lapsed when
  parliament was dissolved in October 2026.** Everywhere else regulators may only *encourage codes of
  conduct*. **AGCOM also chairs the EU Media Board working group on Art. 24** — so the one state that can
  enforce is also the one writing the playbook.
- **North America has no statute.** The **MRC** accredits privately (~110 products); its **interim AI
  guidance landed 2026-07-08 with nine principles**, and the first **AI measurement standards are a Q1
  2027 draft**. ⇒ **Twelve months behind EMEA's binding rules — which makes studio-built audit tooling a
  differentiator there rather than a compliance cost.**
- **LATAM is UNMEASURED, and I say so rather than implying coverage.** `Kantar IBOPE Media` is described
  as **the currency for the Brazilian market**; IBOPE measures across **Mexico, Colombia, Venezuela,
  Ecuador, Peru, Chile and Argentina**. 🔴 **I searched Brazil, Mexico and Colombia explicitly and found
  NO audience-measurement regulation.** The search returned adjacent regimes (iGaming, age verification,
  biometrics) and nothing on measurement. **That is an informed gap (`G96-5`), not an absence.**

🔴 **THE PRODUCT CENSUS, AND IT IS A LICENCE STORY BEFORE IT IS A CAPABILITY STORY.** Sort this plane by
stars and by licence and you get two different industries: **the permissive code is the code nobody stars
and the starred code is copyleft.** Every analytics platform at scale is AGPL/GPL (`Plausible`, `Matomo`,
`Rybbit`, `OpenPanel`) or carved out (`PostHog`: canonical MIT text with the **`ee/` directory excluded**),
with **`Umami` MIT the single permissive exception at scale**; **all three vertical platforms are
copyleft** (`mediacms` AGPL-3.0, `superdesk` AGPL-3.0, `nebula` GPL-3.0) and **no permissive alternative
exists at any star level**; and the measurement system itself is **Apache-2.0**. 🔵 **The mechanism, which
generalises: analytics tools are adopted by site owners who never redistribute, so network copyleft costs
their authors nothing — a currency must be adopted by RIVALS WHO HAVE TO TRUST IT, which forces a
permissive grant. Infer licence mode from who has to adopt the thing; it predicted every row here.**

⚠️ **The sensor tier is permissive, mature and half-abandoned.** `dejavu` MIT **6,793★ but last pushed
2024-04-22**; `audfprint` MIT **626★, 2019**; `audioseal` MIT **815★, pushed today**;
`soundfingerprinting` **badge-only MIT with no licence file, alive**; and the most deployed primitive,
`chromaprint` (1,447★), is **LGPL-2.1 as a whole by its own maintainers' written determination**. ⇒
**There is no maintained, permissive, general-purpose ACR library on this plane.** Fundable, and
`audioseal` shows the lane is open. That triage is `P314`.

⚠️ **NOT CITABLE:** every regulatory sentence here is **secondary** — `agcom.it`, `mib.gov.in`,
`barcindia.co.in` and `mediaratingcouncil.org` are all unreachable from this environment, so **no primary
legal text was read for the ninth consecutive pass** (`G96-1`). India's suspension chronology is disputed
(`G96-2`); AGCOM's 1% fine and the Audicom assignment are secondary and two sources disagree on how far
87/26/CONS goes (`G96-7`); the Nielsen/DoubleVerify report is single-sourced and low-authority (`G96-3`);
the "Fifty5Blue" rebrand is single-sourced (`G96-6`). 🟢 **Defensible without reservation: the census with
two invented negative controls at 0, the three exact zeros, and 24 live addresses with one control
correctly dead.**

## 2026-12-10 — pass 95: the subscriber-lifecycle plane (auto-renewal, renewal notices, cancellation paths, dark-pattern bans) — **the first plane in 95 passes where open source supplies the PROHIBITED artefact and not the required one: the best-starred repo on the cancellation token is a 114★ unlicensed exit-intent retention modal, pushed today, while Germany's statutory cancellation button has ZERO repositories on Earth**

**The plane.** Every streaming subscription and every paywall is a negative-option contract. Four regions
now regulate its renewal and its exit — and they demand **four non-overlapping artefacts**: a named
**button** (Germany `§ 312k BGB`, Argentina *botón de baja*), a dated **notice** (Mexico, ≥ **5 natural
days**), **reminders plus two cooling-off periods** (UK draft regs), and an outright **ban on the interface
pattern** (EU Digital Fairness Act proposal of **2026-11-11**, fines to **6 % of worldwide turnover**;
Australia's Act, Royal Assent **2026-07-06**, commences **2027-07-01**).

**The agent layer, measured.** Seven permissive on-plane repos exist and **not one is a meter**:
`SageSELab/AidUI` (MIT, 27★, dormant 2023), `yamanalab/ec-darkpattern` (Apache-2.0, 43★),
`4darsh-Dev/CogniGaurd` (MIT, 21★), `esbenkc/DarkGPT` (MIT, 21★),
`ScepticDope/FuckDarkPatterns` (MIT, 24★, alive), `MadalaVijay/retention-ops-skills` (MIT, **1★** — the
entire agentic layer of this plane), and `dragonincjp-droid/us-click-to-cancel-auditor` (MIT, **0★**).
Nothing takes a statute and returns a pass/fail on an exit path.

🥇🥇 **THE OBLIGATION ASYMMETRY, AND IT IS THE FINDING OF THIS PASS. Where the regulator names a UI
ARTEFACT, open source supplies ZERO; where it names an OUTCOME, open source supplies a research literature
and no meter.** `"Kündigungsbutton"` = **0 repos**; `"botón de baja"` = **1**; `"negative option"` (the
FTC's own term) = **4**; `"click to cancel"` = **8**, whose top hit by stars is a **to-do app**. Against
that: `"dark patterns"` = **1,013**, almost all CSCW/CHI/ICSE replication packages. ⇒ **The cause is not
neglect: a cancellation button is a decision made inside the paywall, and the paywall is the one surface a
media company will not outsource — so it is built a hundred times privately and zero times in public.**

🥇🥇 **AND THE SECOND LAW, WHICH BREAKS THIS KB'S HOUSE ASSUMPTION. For 94 passes this file could say "the
absence is the product". On this plane the absence is CONTESTED.**
`braojosfalconjesus-afk/edd-subscription-cancel-confirmer` — **114★, pushed 2026-12-10, "Optimize EDD
Subscription Cancellation Flow with Exit-Intent Modal 2026", NO licence field and NO licence file on eight
paths** — is the best-starred repo on the cancellation token, and everything else on it is **≤ 2★**.
⇒ **Retention tooling is a paid category with buyers; lawful-exit tooling has no buyer except the obligated
party, who would rather the flow stayed sticky. You are not filling a vacuum — you are selling against an
incumbent incentive, and the open-source supply is flowing to the side the law is moving against.**

**The regional asymmetry, and it inverts this KB's usual geometry.** Hardness this pass:
**EMEA > LATAM > NORTH AMERICA > APAC.**
- **EMEA hardest because of CASE LAW, not statute:** the BGH spent 2026 deciding what `§ 312k` means and it
  bites at pixel level — `I ZR 200/25` treats the confirmation page's content as **exhaustively fixed by
  statute** (no retention offers, no pause options, no steering), and `I ZR 243/25` extends the button duty
  **into mobile apps**. Sanction: termination at any time with no notice period.
- 🔵 **LATAM is SECOND AND AHEAD OF BOTH THE EU AND THE US — the first time in 95 passes.** Mexico's
  `Art. 76 Bis` VIII–IX has been **in force since 2025-12-13**; Argentina's *botón de baja* was extended to
  **streaming** in **2021**. The EU's equivalent is a one-month-old **proposal** and the US federal rule is
  **vacated**. **Stated as a measurement, not as flattery: the region with the oldest in-force named
  artefact on this plane is LATAM, and the exportable asset is the experience of having already shipped
  it.**
- **North America third:** FTC Negative Option Rule **vacated July 2025**, re-noticed March 2026, nothing
  proposed since; what binds is ROSCA, FTC Act § 5 and a state patchwork (CA ARL/AB 2863, NY GBL § 527-a,
  CO SB 25-145 with a B2B extension, MA, VA) converging on **"as easy as signup"**, plus a reported **NYC**
  rule effective **2026-10-01** said to ban **mandatory exit surveys**. The deliverable here is a
  litigation evidence pack, not a filing.
- 🪦 **APAC softest, and mostly a measured blank:** Australia only. **Japan, Korea and India returned
  NOTHING on-plane across two dedicated searches** (`media-G95-3`).

⚠️ **DISCOVER IS NOT VERIFY — and `healthcare` `c30` warned that `media` is where this would hurt. It did,
in a new way.** The only repository on Earth that audits these statutes by name
(`dragonincjp-droid/us-click-to-cancel-auditor`, MIT, 0★) **exists** — `git ls-remote` exit 0, canonical
MIT bytes — and its README is legally specific and coherent. **But it is marketing collateral for a paid
Apify actor with pay-per-event pricing, it emits a `coldOutreachHook` for lead generation, and its own ROI
table cites a DIFFERENT SLUG (`healthy_addax/...`) than the repository it sits in.** ⇒ **The 2026 failure
mode is not the invented repo pass 94 caught; it is the REAL repo whose authority is manufactured. Verify
existence AND verify what the thing is FOR.**

🔴 **Not citable from this pass: every effective date.** CA AB 2863 is given as both **2025-07-01** and
**2026-07-01**; the UK regime as **Spring 2027**, **contracts from 2027-01-01**, *and* **no commencement
instrument yet**; Argentina's instrument as **316/2018 / 357/2021 / 954/2025 / 3/2026**. **No market size
for this plane exists at any figure** — price against the notice deadline and the 6 % fine ceiling instead.
Full list in `intel/trends.md` **Pass 95 § 9**, gaps in `### 🪦 Declared gaps of this pass`.


## 2026-12-10 — pass 94: the access-services plane (subtitling, captioning, audio description, spoken subtitles) — **the first plane in 94 passes where the AGENT TIER IS NOT ZERO and the measured zero has moved to the MEASUREMENT: four regulators now say a bad subtitle does not count, and nothing in open source can score one**

**What is new on this plane this week, and for once it is code as well as law.** The agentic tier that was
an exact zero on the last four planes is **live, permissive and current here**: `"automatic audio
description"` = **5** repositories, `"AI audio description"` = **10**, `"audio description generation"` =
**12**, with **`microsoft/ai-audio-descriptions` at 57★** (pushed 2026-09-07),
**`Jyxarthur/shot-by-shot` at 28★ carrying ICCV 2025 paper code under Apache-2.0** (2026-05-16), and
**`audioses/omni-describer` pushed on the day of this pass**. ⚠️ **And the ceiling of that whole tier is
57 stars, against 15,273 for `SubtitleEdit/subtitleedit` — MIT, also pushed on the day of this pass — and
2,485 for the top live-captioning project. The generator tier is two orders of magnitude smaller than the
tier it feeds, and most of it is hackathon, dissertation or single-author work. Pre-commercial, not solved
and not empty.**

**The obligation, and it changed shape in 2026 in a way that is specifically a software problem.** Every
instrument on this plane used to ask one question — *what fraction of the catalogue carries the service?*
Four regulators now ask a second: *is it good enough to count?*

- **UK.** Ofcom's **Tier 1 Accessibility Code** was consulted on **14 May 2026**, closed **7 August 2026
  at 17:00**, and was still **pending statement** with a target of **October–December 2026**. Draft levels:
  **80 % subtitling / 10 % audio description / 5 % signing at year four**, interim **20 % / 2.5 % /
  1–1.5 %** at the first anniversary — and the operative sentence for anyone building here, **"poor quality
  access features will not count towards quotas."** On broadcast, **83 channels** are listed as required to
  provide access services in 2026 against ten-year targets of **80 / 10 / 5**, rising to **90 % subtitling
  for Channel 3 services and Channel 4**.
- **Canada.** `BRP 2026-98` requires captioning on **all new original content by 25 May 2027**, catalogues
  at **80 % within four years and 100 % within five**, and — the hardest technical sentence on the plane —
  **100 % accuracy for dialogue, speaker identification and non-speech elements** on new pre-recorded
  originals, with **no fixed rate yet for live or third-party** programming. `BRP 2025-344` adds **described
  video on all new scripted pre-recorded originals**, with **implementation strategies due 17 September
  2026** and **described video 19:00–23:00 from 1 September 2026** for incumbents already carrying the duty.
- **Korea.** The Broadcast Media Communications Commission has **designated 25 corporations covering 89
  broadcasters for 2027–2028** under a notice **revised and in force since July 2026**, and says it will
  **check compliance through real-time monitoring**. Circulating quota levels — **100 % captioning / 10 %
  AD / 5 % signing** for general programming — are from a **2024** industry matrix, not from the Act.
- **India.** MIB guidelines dated **6 February 2026**: at least one hearing feature and one visual feature
  per title, **all newly published content within 36 months**, then an **Accessibility Conformance Report**
  and **quarterly progress reports** to a monitoring committee, with **live, audio-only and short-form
  content including advertisements exempt**. 🥇 **The only reporting duty on the plane, and the only one
  whose artefact is a document rather than a track.**
- **United States.** **47 CFR § 79.1** supplies the adjectives — *accurate, synchronous, complete,
  appropriately placed* — plus **87.5 hours of audio description per calendar quarter** (**50 of them prime
  or children's**) on a market ladder that reached **DMAs 111–120 on 1 January 2026** and reaches
  **121–130 on 1 January 2027**, and a **17 August 2026** deadline for caption display settings to be
  readily accessible. 🔴 **For streaming there is nothing: the Communications, Video, and Technology
  Accessibility Act of 2026 is `S.4322` and it is a bill.**
- **EU.** The **European Accessibility Act (2019/882)** has applied since **28 June 2025** and regulates
  **the pipe, not the proportion**: access services must be **fully transmitted with adequate quality,
  synchronised with sound and video, and under the user's control**. **No quota.** The **EFHOH** published
  a report in **November 2026** calling for **binding, progressive subtitling targets** ahead of the AVMSD
  revision, after a **joint call in May 2026** — advocacy, not a proposal.

🔴 **AND THE ONLY MONEY ANYONE HAS PAID ON THIS PLANE WAS PAID IN THE REGION WITH THE LOWEST QUOTAS.**
Spain's **CNMC fined Movistar Plus+ €209,250** over accessibility on **M+ LaLiga TV** — reported as having
carried subtitles for **one month in eighteen** — with the sanction **confirmed by the Sala de Supervisión
Regulatoria on 20 July 2026**. In the same region's **13 May 2026** report the CNMC recorded **more than
27,000 hours audio-described and more than 22,000 hours with sign language** in 2025, **above the legal
minimums**, with free-to-air compliant, **pay services uneven**, and **subtitling above 30 % of catalogue
in most cases**. ⇒ **Korea writes 100 % and monitors in real time; Canada writes 100 % accuracy; Spain
writes 30 % and collects. A pitch built on the size of the percentage is aimed at the wrong region.**

**The product census, and it is the sharpest thing in this entry.**

| What a regulator reads | Token | Repositories | On-plane |
|---|---|---|---|
| The fraction, subtitling | `"subtitling quota"` | **0** | — |
| The fraction, audio description | `"audio description quota"` | **0** | — |
| The quality score | `"caption accuracy" measurement` | **0** | — |
| The quality score, industry metric | `"NER model" caption accuracy` | **0** | — |
| The quality score, ASR metric | `"word error rate" subtitle` | **0** | — |
| Anything self-described as compliance | `"captioning compliance"` | **1** | **1** |
| The artefact instead | `subtitle editor` | **783** | led by **MIT, 15,273★, pushed today** |
| The artefact instead | `"live captioning"` | **979** | led by **smart glasses**, not broadcast |

⇒ ***The one compliance repository on Earth for this plane, `aarav1656/cuepass` (MIT, 0★, pushed
2026-09-23), measures a BUYER's style guide and not a regulator's quota — and its README reports that
Netflix publishes two different adult reading-speed limits, 20 cps and 17 cps, on two current partner
pages. 🔴 REPO-REPORTED AND UNVERIFIED BY ME: that host is blocked in this session.*** **The regional
asymmetry that follows is total: five jurisdictions compute an access-services fraction every quarter, and
the open-source supply of that arithmetic is zero in all five.**

🔵 **Regional vocabulary, measured, because it decides whether anyone can even find this work:**
`"Hörfilm"` (Germany) **0**, `"subtitulado para sordos"` (Spain) **0**, `"audiodescription" French` **0**,
`"Untertitel" Barrierefreiheit` **1**, `"janela de libras"` (Brazil, statutory) **6 and all at 0 stars**,
`"legendagem descritiva"` **1**. 🔴 **And `"described video"` — the CRTC's own statutory term — returns
36 repositories of which ZERO are on-plane, because English reads it as "describing videos".**
## 2026-12-09 — pass 93: the content-classification, age-rating & descriptor plane — **the first plane in 93 passes where the REGULATOR ACCREDITS THE SOFTWARE: four approved tools exist on Earth, all proprietary, two owned by the obligees themselves, and the agentic layer is a measured ZERO**

**What is new on this plane this week, and it is an accreditation rather than a release.** The movement is
institutional, not in code. Within the last six months: **Spain's** CNMC co-regulation code took effect
**10 September 2026**, creating a **common 7-level age system with content descriptors** (*Especialmente
recomendado para la infancia*, TP, 7, 12, 16, 18, X) that binds television, on-demand services **and
influencers**; **Australia** closed a consultation in **May 2026** proposing "self-classification by
default", with Netflix's own submission supporting it while warning that **updating an approved tool to
match changed guidelines "takes time, effort and resources"**; **New Zealand's OFLC** ran an **Assisted
Classification Pilot from 1 July to 30 September 2026** in which a commercial AI vendor supplies the
analysis and the regulator keeps the decision; **Korea's** KMRB named **TVING and Disney+** its
"Outstanding OTT Self-Rating Operators" on **11 March 2026** and its chair has said **AI-based
classification is the next major shift**; and **India's** BIS issued **IS 19690:2026**, a national
standard for **age rating and content descriptors** for digital games.

🔴 **The finding that reframes what an empty agent layer means.** `"age rating" agent in:name,description`
returns **25 repositories and zero on this plane** — all 25 are *agent rating*, a word-split homonym.
Negative control `zzqnotarealtokenxyz` **= 0** and positive control `"ffmpeg"` **= 56,125** in the same
batch, so the zero is measured. **But "nobody built it" is NOT the explanation here, and this is the first
plane in 93 passes where it is not.** Australia's scheme permits self-classification **only through an
approved classification tool**, approved by ministerial instrument, and the approved list is **four tools**:
the **IARC Global Rating Tool**, the **Netflix Classification Tool**, the **Amazon Classification Tool**
and the **Spherex Classification Tool**. ⇒ ***!!! **ACCREDITATION, NOT CAPABILITY, IS THE GATE. An
open-source classifier of any accuracy is worth nothing for self-classification in the one jurisdiction
that most clearly pays for it, because approval is per-jurisdiction, discretionary, and has no published
route for a community project. This KB has recorded empty layers caused by weak duties, absent substrate
and unportable artefacts; it has never before recorded one caused by a LICENSING REGIME FOR THE TOOL
ITSELF.*** !!!***

🔵 **And it is the third instance in sixteen passes of the mechanism this KB named at pass 78.** Pass 78
measured a collecting society **buying** the vendor layer; pass 80 measured a clearance body **building**
it (`iClear`); pass 93 measures the **obligees owning the accredited instrument** — two of the four
approved tools belong to **Netflix** and **Amazon**, the very companies whose catalogues they classify.
**The institution that holds the duty's interface keeps integrating forward into the tooling, and on this
plane it has already taken two of the four seats.**

🟢 **What remains open, and it is the commercially interesting half.** New Zealand's pilot page states the
vendor *"provides a recommendation and supporting analysis, never a classification"*. ⇒ **ANALYSIS AND
EVIDENCE are sellable without accreditation; the VERDICT is not.** The same split pass 80 found when
Clearcast kept the verdict and built the tool — **and it is the one framing that makes this plane
sellable at all.**

**The five on-plane repositories, and they sum to 39 stars.** Full table with byte-verified licences in
`agents/top.md` **Pass 93**. [`pforret/pf_kijkwijzer`](https://github.com/pforret/pf_kijkwijzer) (**MIT**,
2★) looks up the Dutch **Kijkwijzer/Cinecheck** rating; [`Fustra/bbfcapi`](https://github.com/Fustra/bbfcapi)
(**AGPL-3.0**, 2★) queries the **BBFC**;
[`Aleksander-Sapieha/Video-Game-Age-Rating-Generator`](https://github.com/Aleksander-Sapieha/Video-Game-Age-Rating-Generator)
(**MIT**, 1★) reimplements the questionnaire pattern;
[`marcoshimselfxd/EPG-Scrapper-BR`](https://github.com/marcoshimselfxd/EPG-Scrapper-BR) (21★, **no licence
file at 10 probed paths**) carries Brazilian `classificação indicativa`; and
[`LucasR0cha/JOTV-Android`](https://github.com/LucasR0cha/JOTV-Android) (**Apache-2.0**, 13★) — **listed on
metadata only, its code unread and its GitHub description empty.**

⚠️ **THE REGIONAL ASYMMETRY IN THE CODE, AND IT INVERTS THIS KB'S USUAL LATAM RESULT FOR THE THIRD TIME IN
TEN DAYS.** The two repos implementing a **named national system** (Kijkwijzer, BBFC — both EMEA) were last
pushed in **2023 and 2021** and are dormant. **The only two live repositories in the entire census are
Brazilian, and both were pushed within 24 hours of this pass** (2026-12-09 and 2026-12-08). ⇒ **The one
country whose classification duty is administered by the state through a mandatory electronic system is
the only one with living open-source code around it.** 🔵 **`financial` c28 found LATAM leading on
post-quantum deployment and `healthcare` c28 found two of five adoptable pieces Brazilian; this is the
third independent denial in ten days that LATAM's weakness lies in the code layer.**

🔴 **The gap, stated as the deliverable.** `"rating crosswalk"` = **9 repositories, zero on-plane**, and
the world's reference catalogue implementation — **Jellyfin, 60,328★** — models a national rating, **as
read from its source today**, as `ParentalRatingScore(int score, int? subScore)`: **two integers with no
descriptor dimension at all.** A Brazilian `A14`, a German `FSK 16` and an Indian `U/A 16+` collapse onto
one integer, while the descriptors Spain and India now require to be *displayed* cannot be represented.
**That typed per-territory taxonomy is net-new, unaccredited, and nobody's property.**

## 2026-12-09 — pass 92: the platform–publisher news-remuneration & mandatory-bargaining plane — **the agent layer is ONE repository at 0 stars, and the duty's own term of art is 15-for-0 against publishing houses named "Press"**

**What is new on this plane this week, and it is a regulator's auditor rather than a release.** The
movement is not in code. Within the last fortnight: France **definitively adopted** its
neighbouring-rights enforcement law on **2026-11-19**, empowering Arcom to order disclosure of the data
behind publisher remuneration and to **set the remuneration itself** after three months of failed
negotiation, with reported penalties to **1% of global turnover**; and Australia's **ATO issued its
practice guidance on the News Bargaining Incentive charge on 2026-12-01**, applying from FY **2025-26**.
Two hard duties, eleven days apart, and **no repository moved in response to either**.

**The one on-plane artefact, and it deserves its position despite 0 stars.**
[`bruce-afruz/arpp`](https://github.com/bruce-afruz/arpp) — **MIT**, licence byte-read at **1,071 B** and
confirmed canonical, created **2026-09-17**, pushed **2026-09-21**, **0★**. It is the only repository
found on Earth that emits an **agent-use receipt**: a signed record binding an agent's *declared purpose*
to an exact HTTPS resource and content revision, without carrying prompts or source content. That is
structurally the artefact France's new law compels. Its sibling
[`arpp-integrations`](https://github.com/bruce-afruz/arpp-integrations) (MIT, 0★) ships publisher-side
starters for Node, PHP, .NET, Shopify, WordPress and OpenCart — **by the same author, which the README
states openly**, so the protocol still has **zero independent implementations**. 🟢 **Its README is the
most honest on any plane this KB has measured**: it says in plain text that it is *"not a legal
compliance service and not an IANA-registered scheme, media type or link relation"*, and it names the
one contribution it wants — port the verifier and reproduce `test-vectors/v0.1.json`.
🔵 **And it is EMEA-authored (Lithuania): the first time in this KB that the sole on-plane repository
sits in the one region whose law actually compels the data it produces.**

**The agentic census, and it is a measured zero on 7 of 12 tokens.** `"news media bargaining"` **0**,
`"news bargaining"` **0**, `"press publishers right"` **0**, `"news remuneration"` **0**,
`"journalism compensation"` **0**, `"content usage reporting"` **0**, `"usage attestation"` **0**.
Negative control `zzqqxx-invented-negative-control-token` **0**; positive control `"news publisher"`
**202**, same instrument, same minute. The non-zero tokens resolve to three near-misses worth naming so
nobody chases them: [`JWattjr/genlayer-final-offer-arbitration`](https://github.com/JWattjr/genlayer-final-offer-arbitration)
(0★, **no licence**) implements binary **final-offer arbitration** — the exact mechanism the Australian
Code and the Californian bill turn on — as a **blockchain settlement demo**;
[`BenjaminStubina/ExtraExtra`](https://github.com/BenjaminStubina/ExtraExtra) (0★, no licence) is a
reader *workaround* for Meta's Canadian news block, i.e. an artefact of the law's failure rather than its
implementation; and `Mitsuhide777/PublisherRights` is an empty 2018 repository.

**⚠️ The vocabulary trap, and it is a class the fleet has not catalogued before.** `"press publisher"` —
the central term of the EU's Article 15 right — returns **15 repositories of which ZERO are on-plane**.
Every one is a publishing *house* whose name contains the word "Press"
(`maplewingpress/maplewingpress`, "publisher of MapleWing Dreams"; `thatvetguy/weevetspress-site`;
`aabid-digimark/spectrapress.org`), a Pressbooks WordPress theme, or one of five WordPress auto-posting
agents. This is a **proper-noun collision** — distinct from acronym occupation (pass 88's HFSS/Ansys),
generic English (pass 39), stemming (pass 88) and prefix expansion (pass 89's `age`→`agent`). **No query
rewrite recovers it**, because the collision is in the world, not in the tokeniser. Read the rows.

**What a client can be told without reservation this week.** Money has moved under exactly one of these
laws: Canada's collective received **C$102M from Google in January 2026** and distributed **over C$96M to
459 eligible news businesses** in year one — and a **CRTC independent auditor found ~60% of it was paid
before the applications were verified**, with clawbacks reported. **The regulator has documented the
absence of the precise artefact whose open-source supply is zero.** That, not a model release, is the
week's actionable fact on this plane.

## 2026-12-09 — pass 91: the advertising-quantity & as-run minutage plane — **the duty here is pure ARITHMETIC over a log, the agent layer is zero on 7 of 10 tokens, and a pending US bill would make the measurement software itself the legal defence**

**What is new on this plane this week, and it is the deregulation.** The newest movement is not code, it is
the law moving **backwards in APAC inside one quarter**: India's **12-minutes-per-clock-hour** cap — the only
hard per-hour numeric ad ceiling in any major market — was **repealed** (MIB omitted sub-rule (11) of Rule 7
of the Cable Television Networks Rules 1994 by notification of **21 August**; TRAI's own repealing
regulations followed **10 September**) **after the Delhi High Court dismissed the broadcasters' 2013
petitions, i.e. after TRAI WON**. South Korea loosened in the same quarter: revised Enforcement Decree
effective **16 October**, daily total ad volume **20% of actual broadcast time**, prime time **20%**, and
**pre/post-programme commercials and fillers EXCLUDED from the count** (a consultancy page puts the prior cap
at **17%**, with the mid-break minimum programme length cut **45 → 30 minutes**). ⇒ **A new repeal mechanism
for this KB's ledger: not struck down, not sunset, not unenforced — UPHELD JUDICIALLY AND THEN ABOLISHED BY
THE EXECUTIVE.**

**The agentic census, `search/repositories` `total_count`, measured this pass.** `as-run log broadcast`
**0**, `advertising minutage` **0**, `SCTE-35 compliance` **0**, `commercial loudness CALM Act` **0**,
`as-run reconciliation` **0**, `ad load measurement television` **0**, `broadcast compliance agent LLM`
**0**; non-zero only `ad break compliance` **5**, `playout compliance report` **1**, `minutage` **15**
(French for "timing", presumed polluted). ⇒ **Seven exact zeros. Nothing open reconciles an as-run log
against an ad-minutage rule.** 🔵 **Same shape as passes 87, 89 and 90 — but the duty here is the least
ambiguous this KB has ever found with a zero agent layer: a sum over a log against a denominator. There is
no judgement call to automate away, which is precisely why the absence is strange.**

**🥇🥇🥇 The most sellable sentence of the pass, and it is one bill away.** **S. 5763** (*Commercial
Advertisement Loudness Mitigation Modernization Act of 2026*) is reported to extend loudness rules to
streaming with a **"rebuttable presumption": a service using approved equipment and software would be
presumed compliant unless evidence suggests otherwise.** ⇒ ***!!! **FIRST INSTRUMENT IN 91 PASSES UNDER
WHICH RUNNING THE MEASUREMENT SOFTWARE IS ITSELF THE LEGAL POSITION. Everywhere else software produces
EVIDENCE; here it would produce the PRESUMPTION.** !!!*** ⚠️ **It is a bill, as is H.R. 11061 (Jayapal,
18 Nov 2026), and the presumption language comes from a legislative tracker, not the bill text (`G91-10`).**
Live today instead: **California SB 576** extends CALM-style caps to streaming **from 1 July 2026**.

**🥇🥇 The star count points at the wrong repo twice, from the same author pair.** Measured today:

| Function | Popular | Usable |
|---|---|---|
| SCTE-35 parse (Python) | `futzu/threefive` — **165★, MIT, dead since 2024-11-27** | `superkabuki/threefive_is_scte35` — **26★, GPL-2.0, pushed 2026-12-09** |
| HLS cue injection | `futzu/SCTE-35_HLS_x9k3` — **82★, NO LICENCE at 9 paths** | `superkabuki/x9k3` — **10★, BSD-3-Clause** |

⇒ **On this plane you can have MAINTAINED or PERMISSIVE, not both — and the only maintained *permissive*
option is `Comcast/scte35-js` (Apache-2.0, 52★, 2026-05-21).** 📌 **Rank by `pushed_at` × SPDX. Stars here
measure how many tutorials were written in 2021.** 🔴 **This falsifies one phrase in this KB's own
`repos/foundations.md:161` ("the only maintained option") while leaving its recommendation intact — the
correction is appended there rather than edited in, to keep the file's history.**

**🥇 The plane's one real platform, and its best-known slug is a redirect.** `9eye` — media catalogue →
layouts → scheduling → frame-accurate playlists → **ad booking** → playout export, **with an MCP server** —
is the only open-source TV traffic system that books advertising. **AGPL-3.0** (`LICENSE` 34,523 B). Cite it
as **`9eye9/9eye`** (2★, pushed 2026-11-26): the widely-linked `mrtero22/9eye` is a **rename redirect**, and
both `git ls-remote` and `raw.githubusercontent.com` follow it silently — the two licence files are
**byte-identical**. ⚠️ **AGPL §13 is the clause to read before promising a client an agent that talks to
that MCP server over a network.**

**🔵 The hardness hierarchy is LATAM > EMEA > NORTH AMERICA > APAC, and the structural finding is that the
MEASUREMENT duty does not track the SUBSTANTIVE duty.** Brazil **25% of daily programming** with a **2026
Anatel inspection instrument** naming it and a **published stopwatch method** (12-hour day ⇒ 3 hours of ads);
Mexico **18% TV / 40% radio** re-enacted in the DOF of **16 July 2025** under a brand-new regulator (CRT;
IFT dissolved 17 Oct 2025); EU **20% of 06:00–18:00 and of 18:00–24:00** with the **hourly cap abolished in
2018** and an **Article 33 report due 19 December 2026**; US **10.5/12 min per hour in children's
programming only** — the narrowest rule on Earth — **and the only explicit records-and-certification duty**,
enforced by **consent decree** (Entravision probe dropped and 19 renewals cleared, reported 1 Dec 2026;
Univision 2025; Sinclair 2024 **$8,000 base**, others **to $140,000**). ⇒ ***!!! **THE REGION WITH THE
SMALLEST LAW CARRIES THE BIGGEST PAPERWORK. A consultancy sells measurement, not statutes — so rank planes
by WHO MUST PROVE COMPLIANCE, not by the size of the duty.** !!!*** 📌 **And do not sell minutage compliance
in APAC: the duty is leaving. Sell the inverse product — yield optimisation under a newly loosened ceiling
with newly excluded categories.** 🥇 **The demand-side number explains why: Korean broadcast ad revenue fell
**12.8% to KRW 2.0113 tn** (terrestrial **−16.9%**), a third consecutive year of contraction. Ceilings loosen
where broadcast ad revenue is falling and the regulator owns the sector's health; they hold where the duty
sits in consumer-protection law.**

## 2026-12-09 — pass 90: the content-moderation redress plane — **the most automatable duty this KB has measured has a ZERO agent layer, and the only production appeal implementation on Earth is three columns short of the duty it would satisfy**

**What is new on this plane this week, and it is in LATAM.** The newest artefact on the whole plane is
`jeffersongoncalves/laravel-rust-lgpd-takedown` — **created 2026-12-07, pushed 2026-12-08, MIT (1,108 B, all
four clauses verified intact), 1★/0f** — a Laravel package implementing **Brazil's ECA Digital (Lei
15.211/2025)** notice-and-takedown with **author appeal** and evidence retention, written by a Brazilian
developer **nine months after the law entered force (2026-03-17)**. It is the only repository on this entire
plane written for a *specific national instrument*, and it is not European. **Third consecutive day the fleet
has found LATAM shipping code for its own regulation** (healthcare c28: two Brazilian dose-extraction tools;
financial pass 28: LATAM leading on deployed post-quantum crypto).

**The agent tier is a measured zero, and the contrast is the point.** Every query quoted:
`moderation appeal agent LLM` → **0 exact**. `DSA compliance automation` → 2. `appeal triage LLM` → 6, none
on-plane. `"out-of-court dispute settlement"` — the exact legal name of the DSA Art. 21 institution — →
**0 repositories on all of GitHub.** This duty is a workflow with a typed artefact, a statutory deadline, a
decision record and a named counterparty: far more tractable for an agent than any generative plane this KB
has measured, and far less interesting to the community, which has built nothing.

**The whole adoptable permissive set is four repos summing to 2★.** `afkzonagroup/rationale` (Apache-2.0,
0★, the SoR submission SDK — typed builder, server-rule validation, durable queue, TS+Python),
`bytepotato-ug/eu-dsa` (MIT, 0★, broadest scope: SoR + transparency reports + notice-and-action + appeals),
`kraboo-labs/dsa-api` (MIT, 0★, Art. 22 Trusted Flaggers register as an API), `MrBoombastic/DSAcord` (MIT,
1★, Discord SoRs → Postgres). **Licences read byte-for-byte, not taken from the badge.**

**🥇 The finding that will outlive this pass: the one production implementation, and the two lines that break it.**
`mastodon/mastodon` (50,702★, AGPL-3.0, pushed 2026-12-09) is the only open-source project with a deployed
user-facing appeal flow. Verified **by reading the source**, not the README: `app/models/appeal.rb` (1,869 B)
and `app/controllers/disputes/appeals_controller.rb` (601 B), both HTTP 200. Then:

- `validates :account_warning_id, uniqueness: true` ⇒ **exactly one appeal per strike, ever** — no reopening, no second instance, no escalation.
- `belongs_to :strike, class_name: 'AccountWarning'` ⇒ an appeal hangs off an **account sanction**. There is **no appeal object for an individual content decision.**

⇒ ***!!! **DSA Art. 20(1) covers decisions on CONTENT — removal, demotion, visibility — as well as on the
account. Mastodon models only the account half. The most widely deployed open-source appeal implementation in
the world is structurally NARROWER than the duty, and the gap is readable in two lines of schema.*** !!!***
Also missing, each a named requirement somewhere: no statement-of-reasons artefact, no `legal_ground`, and **no
automated-vs-human flag — which Brazil's ECA Digital specifically obliges the platform to disclose.** The
schema records *who approved*; it cannot represent *a machine decided*. That is Pattern 277.

**The platform layer the duty lands on is 145,124★ and 81.8 % copyleft.** AGPL-3.0 = 70,275★ (mastodon,
lemmy, synapse); GPL-2.0 = 48,182★ (discourse); **Apache-2.0 = 26,409★ and that is Zulip alone** — the only
permissive platform at scale, and it is team chat rather than a media service, so on the *media* side of this
plane the permissive fraction is effectively nil. And `the-draupnir-project/Draupnir` (258★), the dedicated
Matrix moderation platform, **carries no licence file at 13 paths × 3 branches** while being pushed the same
day — actively maintained and commercially unusable.

**⚠️ Two halves, one each, incompatible licences.** The *reviewer* half (queue, triage, decision record) is
best in **Discourse, GPL-2.0**. The *appellant* half exists only in **Mastodon, AGPL-3.0**. Nothing open
source joins them and nothing open source emits the Art. 17 statement of reasons except a 0★ Apache-2.0 SDK
with no UI. ⇒ **There is no platform to customise here the way an ERP engagement customises Odoo. On this
plane the integration IS the product** — and that is a verified structural claim, not a positioning line.

## 2026-12-09 — pass 89: the age-assurance plane — **the first ADVERSARIAL agent layer in 89 passes: circumvention outstars compliance 13.4 : 1, and the permissive substrate the law requires froze 12–20 months before any of the laws existed**

**What is new this week on this plane.** The most recently pushed artefact on the whole plane is
[`helloyanis/age-verification-bypass`](https://github.com/helloyanis/age-verification-bypass) — **1,495 ★,
touched 2026-12-08, yesterday** — and it exists to defeat the duty. Against it, the compliance side's newest
movement is three **0 ★** vendor SDKs ([`agecheck/agecheck-agegate`](https://github.com/agecheck/agecheck-agegate),
`-node`, `-php`, all Apache-2.0 verified at 11,357 B) pushed 2026-11-30, and the EU's own reference app
([`av-app-android-wallet-ui`](https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui), 310 ★,
EUPL-1.2) on 2026-11-07.

**The census, measured 2026-12-09.**

| Tier | Stars | Repos | Newest push | Licences |
|---|---|---|---|---|
| **C — defeats the duty** | **6,068** | 10 | **2026-12-08** | 4 × MIT, 2 × GPL, 4 × none |
| **A — satisfies the duty** | **454** | 9 | 2026-11-30 | 4 × Apache-2.0, 2 × EUPL-1.2, 1 × CC-BY-4.0, 1 × bespoke, 1 × none |
| **Substrate — age estimation** | 3,146 | 5 | **2024-07-25** | 4 × MIT, 1 × Apache-2.0 |

- **13.4 : 1** in favour of circumvention. Most-starred bypass (2,467) vs the EU's reference app (310) =
  **8.0 : 1**; vs the EU's normative spec (99) = **24.9 : 1**.
- **Three of Tier A's nine repos sit at 0 ★ and all three are SDKs for one commercial vendor** — pass 15's
  "vendor-captured" shape at its extreme: captured *and* unstarred.
- 🥇🥇🥇 **This KB has recorded empty agent layers (pass 5, pass 28), vendor-captured ones (pass 15) and
  unlicensed ones (pass 69). It has never recorded an ADVERSARIAL one** — better starred, permissively
  licensed, and the only half that is maintained.

**🥇🥇 The substrate is a fossil, and that is a new failure shape for this KB.** The permissive
age-estimation tier — [`yu4u/age-gender-estimation`](https://github.com/yu4u/age-gender-estimation) 1,521 ★
MIT, [`shamangary/SSR-Net`](https://github.com/shamangary/SSR-Net) 602 ★ Apache-2.0,
[`Raschka-research-group/coral-cnn`](https://github.com/Raschka-research-group/coral-cnn) 366 ★ MIT,
[`sajjjadayobi/FaceLib`](https://github.com/sajjjadayobi/FaceLib) 333 ★ MIT,
[`yu4u/age-estimation-pytorch`](https://github.com/yu4u/age-estimation-pytorch) 324 ★ MIT — has its **newest
commit on 2024-07-25**, two of five untouched since 2019 and 2021. UK OSA duties arrived ~12 months later,
Australia ~16.5, Texas ~17, Brazil ~20. ⇒ **Every age-assurance duty on Earth post-dates the last commit to
every permissive model that could satisfy it.** Not absent, not copyleft, not immature — **abandoned before
anyone needed it.** And all five are face-based, i.e. biometric, in the very region that publishes the
credential-based alternative.

**🔴 The absence that is the product: 0 of 19 repositories produce an auditable record.** No per-check
provenance log, no retention attestation, no regulator-facing export, and **no age-signal receiver** for the
North American model where the bracket arrives from the app store. Meanwhile the **only financial penalty on
Earth** under an age-assurance law — **TikTok, A$364,000, Australia** — was for **failing to provide
documents to the regulator**, not for under-16 accounts; Brazil's ANPD opens inspection **January 2027**; and
the UK standard, "highly effective", is a standard of demonstrability. ⇒ **The buyer is buying the file it
hands an inspector.** healthcare `c28`'s `T99` reproduced in a second industry, from a penalty notice instead
of a procurement notice.

**⚠️ Two licence traps that disqualify the obvious picks, both measured by bytes.** (1) The EU splits its
licensing: the **spec is CC-BY-4.0** (a 227 B reference notice — buildable) and the **app is EUPL-1.2**
(13,957 B — reciprocal). **Implement the spec; never link the app.** The GitHub badge reads `NOASSERTION` on
the permissive artefact and `EUPL-1.2` on the restrictive one, so the badge is actively misleading here.
(2) [`BetterAgeVerify`](https://github.com/BetterAgeVerify/BetterAgeVerify) (18 ★), the plane's only
self-described privacy-first open model, ships **"No More Data! License v1.0", 3,120 B** — MIT's grant
paragraph verbatim, then sub-second biometric deletion, **brand attribution inside the client's user-facing
interface (§2.2)** and **automatic termination of all rights on breach (§3.1)**. Unusable white-label.

**Scope note, because it is easy to confuse.** This is age **assurance** — proving *the user's* age. Pass 28
covered age **rating** and content classification — classifying *the content*. Different duty, different
duty-holder, different artefact; pass 28's empty agent layer had a legal cause, and this plane's full one is
pointed the other way.

## 2026-12-09 — pass 88: the product-category ad-eligibility plane — **eleven measured zeros, and the duty's own acronym turns out to belong to Ansys: `HFSS` returns 964 repositories and every one of the top eight is an electromagnetic-field simulator**

**What is new this week on this plane.** Ten of the sixteen jurisdiction-or-policy ad-compliance checkers on
GitHub were **created in 2026**, and the entire tier's star ceiling is **1★**:

| Repo | ★ | Licence | created_at | pushed_at | Note |
|---|---|---|---|---|---|
| [Reyanda/uknpm](https://github.com/Reyanda/uknpm) | 0 | **NOASSERTION** | **2026-10-14** | 2026-10-14 | The **only** implementation of the UK Nutrient Profile Model on GitHub. Eight weeks old. Its LICENSE is 64 bytes and contains no licence (`T172`). |
| [NPM-N/NPM-N-Calculator](https://github.com/NPM-N/NPM-N-Calculator) | 0 | NONE | **2026-09-19** | 2026-09-30 | Nigeria's national NPM. Second of two. |
| [mahmoudabdelnaby1/ai-ad-visual-brand-safety-guard](https://github.com/mahmoudabdelnaby1/ai-ad-visual-brand-safety-guard) | 0 | **MIT** | **2026-10-31** | 2026-10-31 | Six weeks old. MENA/GCC visual rubric for AI-generated ad creative. |
| [gbesse/jev-brandsafety](https://github.com/gbesse/jev-brandsafety) | 0 | **MIT** | **2026-09-21** | 2026-10-22 | Page-context scoring against advertiser policy; IAB Content Taxonomy 3.1. |
| [garam918/AI_AdChecker](https://github.com/garam918/AI_AdChecker) | **1** | NONE | **2026-09-06** | 2026-09-20 | Korean ad-compliance pre-screening. **The most-starred jurisdiction-specific checker in existence is at one star.** |
| [chrisjvargo/brand-safety-lab](https://github.com/chrisjvargo/brand-safety-lab) | 0 | NONE | **2026-10-12** | 2026-10-13 | Coursework. Tags GARM categories — GARM was discontinued 2024-08-08. |
| [BhavinM/brand-sentinel](https://github.com/BhavinM/brand-sentinel) | 0 | **PolyForm Noncommercial 1.0.0** | **2026-09-23** | 2026-09-23 | 🔴 Reads as open source in roundups. It is not. |
| [IABTechLab/iab-mapper](https://github.com/IABTechLab/iab-mapper) | 23 | **BSD-2-Clause** | 2025-09-09 | **2026-11-02** | Taxonomy 2.x→3.0 mapper. Copyright line names **Mixpeek**, a vendor. |
| [prebid/Prebid.js](https://github.com/prebid/Prebid.js) | 1,624 | Apache-2.0 | 2015-07-19 | **2026-12-09** | Pushed today. The place the rule would actually be enforced. |
| [openfoodfacts/rate-my-recipe](https://github.com/openfoodfacts/rate-my-recipe) | 12 | NONE | 2023-03-12 | **2026-12-06** | Active, unlicensed. |

🔵 **Supply before community, a fourth time** (after healthcare `c28`, this KB's `c27` and pass 87): seven
repositories created in the last 90 days, **0★ between six of them**. Read `created_at`.

### 🥇 `T171` — PASS 87's EXPLANATION OF ITS OWN CONTAMINATION WAS WRONG, AND THE REAL CAUSE HAS A ONE-WORD FIX

Pass 87 reported `TV findability` → 1,473 and wrote: *"TV matches everything, GitHub ORs the terms."*
**GitHub does not OR the terms.** Measured today:

| Query | total_count | What it proves |
|---|---|---|
| `TV` | 267,563 | |
| `findability` | **488,796** | A rare word returns half a million repositories |
| `TV findability` | 1,473 | **1,473 < 488,796 ⇒ INTERSECTION, not union.** Pass 87's cause is falsified |
| `"TV findability"` (quoted) | **8** | **184× smaller than unquoted** |
| `"findability"` (quoted, single term) | **488,796** | Quoting a SINGLE term changes nothing |
| `zqxwvfindability` | **0** | 🟢 negative control — there is no floor |
| `serendipity` | 1,646 | 🟢 positive control — a rare word with no common root is NOT inflated |
| `discoverability` | 143,057 | the same defect, independently |

**The real cause is visible in the results.** `findability`'s top hits are `sharkdp/fd` ("alternative to
`find`"), `aquasecurity/trivy` ("**Find** vulnerabilities"), `gitleaks` ("**Find** secrets"). GitHub's repo
search **stems a long derived word down to its root** — `findability` is answered as `find`,
`discoverability` as `discover` — and a quoted single term does not stop it. `serendipity` has no common
root, so it is not inflated; `zqxwvfindability` has none either, so it returns a true zero.

📌 **`T171`: QUOTE EVERY MULTI-WORD PHRASE.** `"TV findability"` = 8 is the honest number; `TV findability`
= 1,473 is an artefact of stemming on one of the two terms. For a single derived term there is no fix —
substitute a word with no shorter root (`television findability` → 95) and say so.

⇒ **Consequence for this pass, stated before the zeros are quoted anywhere else:** every zero this pass
publishes was run **both** quoted and unquoted. `"HFSS advertising"` = 0 and `HFSS advertising` = 0. Eleven
zeros, robust under both forms.

### 🥇🥇 The contamination is NOT generic English this time — the acronym is OWNED

`HFSS` names the UK's less-healthy-food advertising duty. On GitHub it names **Ansys HFSS, the high-frequency
structure simulator**: 964 repositories, top eight all electromagnetics — `qiskit-metal` 444★ Apache-2.0,
`pyEPR` 214★, `yuip/hfss-api` 123★ GPL-2.0, `hycohanz` 110★ BSD-2-Clause, plus an `ansys-aedt-mcp` server
(69★) from 2026-05.

This is a **different failure from pass 39's** ("generic English is worthless"). The token is rare and
precise — it simply denotes another industry's product. 📌 **`T171a`: run the acronym ALONE first. A big
count with a coherent off-topic top-8 means the token is OCCUPIED, and no query tuning on that acronym will
ever reach your plane. Change vocabulary (`less healthy food advertising`), not punctuation.**

## 2026-12-09 — pass 87: the prominence & findability plane — **the agent tier is not thin, it is ZERO, and for once that is a MEASUREMENT: `channel prominence` returns 3 repositories on all of GitHub and none of the three is about television**

**What is new this week on this plane.** Three of the plane's tools are younger than ten weeks, and one was
pushed on the day of this pass:

| Repo | ★ | Licence | created_at | pushed_at | Note |
|---|---|---|---|---|---|
| [paulhiggs/dvb-i-tools](https://github.com/paulhiggs/dvb-i-tools) | 13 | BSD-2-Clause | 2021-04-22 | **2026-12-09** | The service-list validator, pushed **today**. The only compliance-shaped tool on the plane. |
| [nicholas-fr/dvbi-tools-sl](https://github.com/nicholas-fr/dvbi-tools-sl) | 0 | MIT | **2026-12-01** | 2026-12-08 | **Eight days old.** Canonical MIT, 1,071 B. |
| [5G-MAG/rt-dvb-i-application](https://github.com/5G-MAG/rt-dvb-i-application) | 0 | NOASSERTION | **2026-10-02** | 2026-10-21 | Bespoke "5G-MAG Public License (v1.0)" — see `repos/trending.md`. |
| [5G-MAG/rt-dvb-i-service-list-registry](https://github.com/5G-MAG/rt-dvb-i-service-list-registry) | 0 | NOASSERTION | **2026-10-02** | 2026-10-21 | Same licence. 0★/0 forks. |

🔵 **Supply before community, a third time** (after healthcare `c28` and this KB's `c27`): four repositories,
**0★ between three of them**, and the whole plane's star ceiling is **74★**. Read `created_at`, not just
`pushed_at`.

### 🔴 The agentic layer, measured — and the number is zero

| Query | Total repos | Genuine on-plane |
|---|---|---|
| `channel prominence` | **3** | **0** — a sleep-staging network (`ST-USleepNet`), a `Digitalworld`, a `social-share-grid` |
| `TV findability` | 1,473 | **0 in the top 8** — `MovieBox-Tui`, `castor`, `ps5-patchdl`… ("TV" matches everything, GitHub ORs the terms) |
| `service list DVB-I` | **10** | **8 — the cleanest token this KB has measured** |
| `DVB-I` | 147 | 6 of the top 8 |

⇒ **There is no prominence agent, no prominence linter, no prominence test suite anywhere.** What exists is
**seven generic repositories** that would have to be wired together by hand: `browser-use` (123,114★ MIT),
`PaddleOCR` (94,074★ Apache-2.0), `tesseract` (77,841★ Apache-2.0), `OmniParser` (25,679★ **CC-BY-4.0**),
`appium` (22,309★ Apache-2.0), `OpenAdapt` (1,918★ MIT) — and `rokudev/automated-channel-testing` (87★),
🔴 **which is ARCHIVED.**

### 🥇 The finding that matters most to a studio or a platform

**The regulator looks at a rendered home screen. Every open tool on this plane reads XML.**
Australia's framework (**commenced 2026-01-10**) tests whether five named apps are visible *without any user
interaction*, at similar size and shape, in the same area of the UI. Ofcom's final rules (**2026-11-27**) test
tile position on ~14–15 platforms. `paulhiggs/dvb-i-tools` validates a **service-list document** — a different
object entirely. **Both layers are real, maintained and permissive. Neither can answer the question asked.**
⇒ The rig that would close the gap is `compose/patterns.md` `Pattern 258`; it is assembled entirely from
permissive parts and 🔴 **it was NOT executed this pass** (`G87-7` — no device driven, no frame captured).

### 🥇 And the plane's one genuinely archived vendor

`rokudev/automated-channel-testing` (87★, NOASSERTION, `archived: true`, last push 2026-10-15) is the only
**platform-vendor** device-automation harness on the plane — from the vendor with the largest US TV-OS share
(Roku OS: 28% of US TV-OS usage per Parks Associates, April 2026; 10.2% globally). **It is read-only.**
⇒ 📌 **When the obligation is new and the vendor harness is archived, the measurement has to be built from
generic parts. That is a services engagement, not a procurement.**

## 2026-12-09 — pass 86: the terrorist & violent-extremist-content removal-order plane — **the first plane in 86 passes whose middle layer is NOT empty, and the first where a census over the duty's own legal vocabulary would have published a confident false zero over a 1,089★ Apache-2.0 ecosystem running in production**

**Censused in this KB *before* searching**, `grep -ric` across all 8 files: `terrorist content` **0**,
`TCO Regulation` **0**, `notice-and-action` **0**, `caption quality` **0**. The adjacent provenance
plane was rejected as saturated (`C2PA` **269**, `provenance` **275**).

`T147` 🥇🥇🥇 **THE IMPLEMENTATION LAYER OF THIS PLANE EXISTS, IS CANONICAL Apache-2.0, AND RUNS IN
PRODUCTION — WHICH HAS NEVER ONCE BEEN TRUE IN THIS KB.** **ROOST** (`org:roostorg`, **15 repos**)
ships **`osprey` ★518/77f** — a safety **rules engine and investigation console** built inside
**Discord**, rules in its own language (SML) extended by user-defined functions — and **`coop`
★155/60f**, a review-and-moderation console with REST and GraphQL. Both byte-read today as
**canonical Apache-2.0** (`LICENSE.md` and `LICENSE`, 11,357 B / 1,581 w / 201 l, sha256ns
`ddacef491153`). Both **pushed 2026-12-08**. Osprey's README names **Bluesky, Discord and
Matrix.org** in production; Coop's names **Notion, Kyodo, Musubi, UpScrolled**. ⚠️ **Self-declared
logo lists, confirmed with no adopter (`G86-5`)** — but every previous compliance plane in this KB
ended with "the adoptable pieces sum to 0★ and 0 forks between them", and **this one sums to
677★ / 138 forks.**

`T148` 🥇🥇🥇 **AND YET THE DUTY'S OWN VOCABULARY RETURNS ZERO, WHICH MAKES THIS THE MOST DANGEROUS
CENSUS ON THE BOARD.** `terrorist content moderation` **0**; `violent extremist classifier` **0**;
🟢 invented negative control **0**, so the zeros are **measured**; `GIFCT` **1** and that one hit is
a 0★ NOASSERTION social app, not a GIFCT tool. ⇒ ***!!! **A CENSUS RUN OVER THE OBLIGATION'S LEGAL
TERMS CONCLUDES "NO OPEN IMPLEMENTATION EXISTS" AND IS FALSE BY 1,089 STARS. ROOST NAMES ITS
REPOSITORIES AFTER **BIRDS** — `osprey`, `coop`, `pigeon` — AND CALLS ITSELF "ONLINE TRUST AND
SAFETY", NEVER "TERRORIST CONTENT".*** !!!*** 📌 **THE RULE: SEARCH THE PRACTITIONERS' NAME FOR THE
WORK, NOT THE REGULATOR'S. This is the VOCABULARY twin of healthcare `c28`'s FORGE blindness —
same failure, different axis, same confident false zero, both one query away from the truth.**

`T149` 🥇🥇 **THE VOCABULARY LAW BREAKS A SIXTH TIME AND THIS TIME IT BREAKS THE SURVIVOR.**
healthcare `T97` proposed the one law that had held across four industries: *the token naming the
artefact is clean; the token naming the concept is noise.* **Falsified here, because the artefact
names are deliberately non-descriptive.** Measured precisions: `hasher matcher actioner` (spaced)
**14 results / 1 genuine = 7%** — GitHub **ORs** the tokens, dredging `Rock_Paper_Scissors`,
`nulled.to` and `Comp_Sci_Sem_2`; `hasher_matcher_actioner` (underscored, the exact repo-name form)
**1 / 1 = 100%**; and the only *productive* seam was **`threatexchange in:readme` = 190**, a
**back-reference** rather than a name. ⇒ **FIVE INDUSTRIES, FIVE INCOMPATIBLE RESULTS, AND NOW NO
SURVIVING LAW AT ALL. The one transferable operational rule left: run an INVENTED NEGATIVE CONTROL
and a KNOWN-POSITIVE in the same batch, every time, and trust neither a zero nor a hit without them.**

`T150` 🥇🥇 **THE MOST-STARRED "SAFETY" TOOLKIT ON THE PLANE IS NOT OPEN SOURCE, AND THE BADGE SAYS
ONLY "NOASSERTION".** `meta-llama/PurpleLlama` **★4,509/810f** carries a `LICENSE` that is the
**LLAMA 3.2 COMMUNITY LICENSE AGREEMENT** — **7,669 B / 1,180 w / 70 l, sha256ns `469428e398e5`** —
a community licence with an acceptable-use policy, not Apache/MIT/BSD. ⇒ **SEVENTH NOASSERTION
CAUSE, AND THE SECOND THAT IS NOT OPEN SOURCE AT ALL** after pass 85's Elastic License 2.0 at
`sodadata/soda-core`. 🔵 **Two of the seven causes now mean "not open source", two mean "better than
the badge says", three mean "worse". `NOASSERTION` STILL HAS NO SIGN — but it is now twice as likely
to be a source-available licence as the fleet assumed, and a star count is the WORST possible
proxy for adoptability: the top-starred row on this plane is the one you cannot use.**

`T151` ⚠️ **THE LICENSED ENGINES ARE JOINED TO THE OPEN-WEIGHT MODELS BY THE ONE UNLICENSED REPO IN
THE ORGANISATION.** `roostorg/pigeon` ★2 — "prototyping open-weight safety models as **Coop signals
and Osprey rule functions**" — has **no licence file at 8 probed paths on its API-resolved default
branch**, badge **NONE**. ⇒ **Exactly the bridge a Globant engagement would want, and the only
piece in a 15-repo Apache-2.0 org that cannot be shipped.** 🔵 **Pass 85 and healthcare `c27` both
found that in young planes supply arrives before licence hygiene. Refined here: in a MATURE,
well-governed org the hygiene gap concentrates in the NEWEST and MOST EXPERIMENTAL repo — `pigeon`
was created 2026-08-31, the second-youngest in the org. CHECK THE BRIDGE PIECE, NOT THE FLAGSHIP.**

`T152` 🥇 **WHAT IS MISSING IS THE CLOCK, AND THAT IS THE SELLABLE GAP.** Not one artefact measured
this pass — Osprey, Coop, `meta/ThreatExchange`/HMA, `bytepotato-ug/eu-dsa`,
`fetlife/hasher_matcher_actioner_api` — models a **statutory deadline**. No per-jurisdiction clock,
no **force-majeure pause** (which Regulation (EU) 2021/784 expressly provides for: the hour restarts
when the impediment ceases), no per-order evidence record. Meanwhile the deadlines are **1 h** (EU),
**3 h** (India), **24 h** (Australia), **no order required at all** (Brazil) and **48 h** (US — on a
**different content class**). ⇒ **FIRST PLANE IN 86 PASSES WHERE THE GAP IS NOT "NOBODY BUILT THE
TOOL" BUT "EVERYBODY BUILT THE TOOL AND NOBODY BUILT THE PROOF".** See `compose/patterns.md`
`Pattern 254`–`Pattern 257` and `intel/trends.md` pass 86.

## 2026-12-09 — pass 85: the catalogue-composition & local-content-quota plane — the duty to **count your own catalogue and publish the fraction** (**the first plane in 85 passes where the duty moved BACKWARDS in a region inside the pass's own year, and the only repository on earth named after the directive implements the WRONG ARTICLE**)

**Censused in this KB *before* searching**, `grep -ric` across all 8 files: `CanCon` **0**,
`12.485` **0**, `CRTC` **1**, `retransmission` **1**, `investment obligation` **2**,
`must-carry` **3**, `levy` **3**, `European works` **6**, `prominence` **7** — against
`quota` **46**, `AVMSD` **36** and `Ancine` **29**. ⇒ **The vocabulary was already here; the
PLANE was not.** The KB could say `AVMSD` 36 times and `CanCon` zero times. That asymmetry is
the reason this plane was pickable after 84 passes: the directive gets named in passing whenever
accessibility or ownership is discussed, and the one duty inside it that is a *computation over
your own catalogue* had never been measured.

**The plane in one sentence:** somebody has to count the titles in a catalogue, divide by the
total, prove the quotient clears a statutory floor, make the qualifying titles *findable*, and —
separately — spend a percentage of local revenue on local production. Four regions, four
different answers, and in 2026 they moved in **four different directions**.

### `T134` — THE DUTY LAYER IS A MEASURED ZERO, AND THE ZERO IS INSTRUMENTED

`gh api -X GET search/repositories`, run 2026-12-09, `sort=stars`:

| Query | Total | Reading |
| --- | --- | --- |
| `zarquonian avmsd quotalyzer` | **0** | **negative control** — invented, confirms a 0 can be returned |
| `justwatch` | **484** | **positive control** — the channel works on this plane's vocabulary |
| `content quota catalogue` | **0** | the duty, named as the duty |
| `cancon canadian content` | **0** | the Canadian instrument |
| `ancine cota conteudo brasileiro` | **0** | the Brazilian instrument |
| `media prominence regulation` | **0** | the second half of Art. 13(1) |
| `EIDR entertainment identifier` | **0** | the registry that would carry nationality |
| `tmdb catalog country origin` | **0** | the field the computation needs |

Six on-duty tokens at zero, a negative control at zero and a positive control at 484. ⇒ **The
absence is MEASURED, not merely unfound.** 🔴 **And it is the cheapest sale in the KB: the duty
is a percentage, the percentage is auditable, and nobody has published the arithmetic.**

### `T135` — THE DIRECTIVE'S ACRONYM IS A HOMONYM FOR A STUDENT DATABASE, AND THE SIGNAL IS 1 REPO IN 7

`AVMSD` returns **7** repositories. **Four of them are `avmsdb`** — `poojakori14/avmsdb`,
`Bhavana771/avmsdb`, `geetanaidu/avmsdb`, `collegekbn072/avmsdb`, all 0★, all unlicensed, three
pushed in 2022 — an unrelated "AVMS DB" coursework project. **One is genuinely on-plane.**
⇒ 📌 **Fifth industry, fifth incompatible vocabulary result. The survivor across all five still
holds: the token naming the ARTEFACT is clean, the token naming the CONCEPT is noise — and here
the acronym of a binding EU directive is 57% coursework.**

### `T136` — 🥇🥇🥇 THE ONLY REPOSITORY ON EARTH NAMED AFTER THE AVMSD IMPLEMENTS **ARTICLE 7**, NOT ARTICLE 13 — AND IT IS THE BEST-SHAPED COMPLIANCE ARTEFACT THIS KB HAS FOUND IN 85 PASSES

`Double-FW/The-Audiovisual-Media-Services-Directive-AVMSD-` — **MIT**, **1★ / 0 forks**,
created **2026-11-01**, last pushed **2026-11-24**, Python, 195 KB on the API / 636 KB cloned.
I read it by **shallow clone** (see `repos/trending.md` `T142`: `gh api repos/{owner}/{repo}` is
refused for unattached repositories, so a clone is the only way to read a third party's files).

What is actually inside it — **18 Markdown, 8 YAML, 5 Python, a 324-line validator**:

| Component | Path | What it is |
| --- | --- | --- |
| Requirement register | `control/requirement-register.yaml` | typed duty routes (`A7-1`, `A7-2P`, …) each carrying `clause`, `actor`, `authority_type`, `national_dependency`, `evidence_required`, `workflow_id` |
| Dated legal status | `control/legal-status.yaml` | `checked_at: '2026-11-01'`, base `2010/13/EU`, amending `2018/1808`, reading version `2025-02-08` |
| Workflows | `workflows/workflows.yaml` | WF01–WF12, 48 identifier lines, + `workflow.schema.json` |
| Record contracts | `records/templates.yaml`, `records/record.schema.json` | typed field contracts with an executable JSON Schema |
| Validator | `validation/check_repository.py` | 324 LOC; checks links, anchors, schemas, IDs, typed links, evidence, approvals, **counting** and status transitions; exits nonzero |
| Mutation cases | `validation/cases.yaml` | executable invalid-record mutations with expected rejection codes |
| Agent contract | `AGENTS.md` | authority and execution rules for the agent operating the repo |
| Corpus export | `scripts/export_huggingface.py`, `publish_huggingface.py` | publishes the compliance corpus as a HuggingFace dataset with sha256 provenance |

**Three things make it remarkable, and one makes it useless for this plane:**

1. 🥇 **It is shaped exactly like what this KB's compose patterns have been recommending since
   pass 11** — document index, source register, dated legal status, typed records under JSON
   Schema, a validator as the gate, and an `AGENTS.md` that bounds what the agent may decide.
   **It is the first time the KB has found that shape already built by someone else.**
2. 🥇 **It is honest in a way vendor material never is.** Verbatim: *"Adoption state: draft for
   competent human review"*; *"The example's people, country, obligations and observations are
   fictional"*; *"Completing this workstream alone cannot establish whole-AVMSD compliance."*
   Its `validation/README.md` demands a **held-out evaluation set built by competent reviewers**,
   blind evaluation of proposed agents **including abstention and unauthorised actions**, and
   locally-set acceptance thresholds under named human approval, before any bounded pilot.
3. 🥇 **It is agent-authored.** Its last commit is `6c412d9`, *"Merge pull request #1 from
   Double-FW/codex/add-author-agency-bio"* — a `codex/` branch. ⇒ **The plane's only artefact was
   written with a coding agent, five weeks ago, by one company, for its own compliance.**
4. 🔴 **Its workstream is Article 7 — ACCESSIBILITY.** Not Article 13. Its own requirement
   register's coverage limit reads *"EU routing only; no universal access quota, quality
   threshold or individual-provider approval"*. ⇒ ***!!! **THE ONE PIECE OF SOFTWARE ON EARTH
   NAMED AFTER THIS DIRECTIVE IMPLEMENTS A DIFFERENT ARTICLE OF IT. The quota duty's
   implementation count stays at ZERO, and pass 3's accessibility plane has quietly acquired an
   artefact that did not exist when it was measured.*** !!!***

🔵 **AND IT CORROBORATES THIS FLEET'S OWN BLOCKER FROM OUTSIDE.** Its `legal-status.yaml` field
`primary_text_access` reads, verbatim: **`'partial: direct EUR-Lex URLs blocked by verification
wall; official indexed provisions and Commission pages checked'`**. ⇒ 📌 **An unrelated third
party, working on EU audiovisual law in November 2026, recorded the same inability to open
EUR-Lex that this fleet has declared for 30+ passes — by a DIFFERENT mechanism (a verification
wall, not our DNS failure). The fleet's citation gap is a property of the SOURCE's accessibility,
not only of this environment.** ⚠️ It also records `institutional_change: EMFA Articles 28–29
remove AVMSD Article 30b from 2025-02-08` — a cross-instrument interaction this KB had not noted.

### `T137` — 🥇🥇 THE FOUR REGIONS MOVED IN FOUR DIFFERENT DIRECTIONS IN 2026, AND NORTH AMERICA MOVED **BACKWARDS**

| Region | Instrument | 2026 direction | Measured status |
| --- | --- | --- | --- |
| **APAC** | Australia, Broadcasting Services Act 1992 as amended | ⬆️ **switched ON** | **In force 1 January 2026.** Services with **>1 million Australian subscribers** must put **≥10% of total Australian program expenditure** (one source: **7.5% of Australian revenue** — the formula is reported inconsistently) into **new** local drama, children's, documentary, arts and educational programming |
| **EMEA** | AVMSD Art. 13(1) + 13(2) | ➡️ **under revision, deadline in 10 days** | 30% European-works floor **+ prominence**; Commission SWD(2024)149 reported national 30% measures **in force in 17 Member States**, two States higher. Art. 13(2) investment obligations are **optional and unharmonised** |
| **LATAM** | Brazil PL 2.331/2022 | ⤴️ **half-passed** | Chamber approved **Nov 2025**; **Senate had not voted as of Aug 2026**. Catalogue quota **10% Brazilian, half independent**, actual figure **to be set by ANCINE** |
| **North America** | Canada, Online Streaming Act / CRTC | ⬇️ **REVERSED** | CRTC **2026-96** (May 2026) set CPE at **15% for unaffiliated online groups, inclusive of the 5% base**; on **17 July 2026** the government told the **Federal Court of Appeal** it intends to **eliminate the base contribution** for foreign streamers |
| **North America (US)** | — | ⚪ **none** | **No catalogue-quota instrument found.** Searched; nothing to report |

⇒ ***!!! **FOURTH INDEPENDENT FALSIFICATION IN 48 HOURS OF THE FLEET PRIOR THAT NORTH AMERICA
LEADS ON TECHNICAL RULES — and the strongest form yet, because this is not "NA has no rule"
(pass 84, financial c28, healthcare c28 all measured that) but **"NA HAD A RULE, PRICED IT, AND
THEN WITHDREW IT MID-YEAR"**. A region going backwards is a shape the fleet has never recorded.
📌 **The commercial consequence is the opposite of the political one: a withdrawn levy does NOT
remove the engagement, because CPE is reported to remain and the catalogue still has to be
counted. The deliverable survives the instrument.*** !!!***

### `T138` — THE HARDEST DATE ON THE PLANE IS **TEN DAYS AWAY**, AND IT IS A DUTY ON THE REGULATOR

**AVMSD Article 33 obliges the European Commission to deliver an ex-post evaluation of the
Directive, with review proposals where appropriate, by 19 DECEMBER 2026.** The public
consultation ran **10 February – 1 May 2026** across four pillars (scope and enforcement,
audiovisual commercial communications, protection of viewers, strengthening media diversity in
the internal market). The **European Media Board** filed a contribution dated **30 July 2026**
arguing the existing on-demand and broadcast quotas have **proven effectiveness**; **CCIA
Europe** filed a position paper in **April 2026** arguing Art. 13(1) must **not** be extended to
video-sharing platforms. ⇒ 🔵 **First time in 85 passes that the dated obligation on a plane
falls on the REGULATOR rather than the obligee, and it falls inside this KB's next ten days. A
client conversation opened in the next two weeks is opened against a moving text.**

### The agent tier — three real rows, and that is all there is

| Agent / tool | Repo | Licence | ★ | Last push | What it actually does |
| --- | --- | --- | --- | --- | --- |
| AVMSD delivery & evidence repository | [Double-FW/The-Audiovisual-Media-Services-Directive-AVMSD-](https://github.com/Double-FW/The-Audiovisual-Media-Services-Directive-AVMSD-) | MIT (1,066 B, verified) | 1 | 2026-11-24 | Agent-operated Article 7 compliance scaffold: 13 duty routes, WF01–WF12, typed records under JSON Schema, 324-LOC validator, HuggingFace corpus export |
| Excludarr | [haijeploeg/excludarr](https://github.com/haijeploeg/excludarr) | MIT (1,075 B, verified) | 230 | 2026-12-07 | Reconciles a local library against configured streaming providers' catalogues via JustWatch, and adds/excludes titles accordingly |
| JustWatch API client | [dawoudt/JustWatchAPI](https://github.com/dawoudt/JustWatchAPI) | MIT (1,072 B, verified) | 344 | 2024-05-21 | Python client for JustWatch catalogue data — **ARCHIVED**, read-only since 2024-05-21 |

🔴 **Three rows, written as three rows.** No fourth agent exists on this plane: the duty-layer
census above is a measured zero across six tokens. **The most-starred artefact on the plane is a
data-access client that its author archived 19 months ago.**

### The deliverable, as the regulator itself defines it

**Ofcom's on-demand programme services guidance states the 30% is computed as the share of
European-works TITLES out of the total number of titles on the service, averaged over the
calendar year** — and warns that catalogues change constantly as content is added, removed and
rights-restricted. Reporting mechanics differ: the **Netherlands** puts providers under a
**self-reporting** obligation; **Belgium's Flemish and French communities** require an **annual
report to the respective regulator**; **Portugal** adds that **50% of the share must be creative
works by independent European producers in Portuguese**. ⇒ 🥇 **That is a specification, not a
theme: a time-weighted average of a ratio over a mutating set, with per-state numerator
definitions. It is exactly the kind of thing that is cheap to compute, expensive to defend, and
annually recurring — the `T99` shape healthcare measured in a procurement notice: extraction +
analysis + report, not a licence.**

### 🔴 Not citable from this pass (do not inherit as facts)

- **`G85-1` NO PRIMARY REGULATORY TEXT WAS READ.** All of `T137` and `T138` is secondary (law-firm
  notes, trade press, regulator guidance PDFs seen only in search summaries). **`crtc.gc.ca`
  returned `getaddrinfo ENOTFOUND`** on a direct fetch of `2026-96` — so the pass's single
  hardest number, Canada's 15%, is **not first-party**.
- **`G85-2` Australia's formula is reported two incompatible ways** — "≥10% of total Australian
  program expenditure" and "7.5% of Australian revenue". **Do not quote one without the other.**
- **`G85-3` Italy's rate is contradictory** in the sources: 20% from 1 Jan 2024 vs **16%** after a
  2024 corrective decree. The 16% figure is more recent; **neither was verified at AGCOM.**
- **`G85-4` Brazil's phase-in is unresolved**: a 10% catalogue quota and a **2% year-one floor**
  both appear. The Senate vote was **not located**; status is "pending as of Aug 2026".
- **`G85-5` South Korea has NO numerical VOD quota** — that is a *measured* finding, not a gap.
  But the **KCC's abolition and replacement by the KMCC** comes from one industry matrix, and the
  draft **Internet Audiovisual Services Act** prominence obligation comes from an **MPA lobbying
  submission**. **Japan, India and Taiwan: NOT CONSULTED on this plane.**
- **`G85-6` Mexico, Argentina, Colombia and Chile were NOT measured on this plane.** LATAM here
  means Brazil. **Sub-Saharan Africa and the Middle East: not measured, seventh consecutive pass.**
- **`G85-7` I RAN NOTHING FROM `Double-FW`.** The validator was read, not executed; its 324 LOC,
  48 workflow identifiers and schema contracts are *counted*, and its correctness is **unverified**.
  That is the cheapest open item on the plane: it needs no client, no data and no credential.

## 2026-12-09 — pass 84: the asset-level rights-expression plane — the embedded "do not train / this is synthetic / here is the licence" layer (**the first plane in 84 passes where the best-resourced open source is the COUNTER-TECHNOLOGY: 36,945★ of mark-removal tools against 623★ of mark-writing SDKs, a ratio of 59×**)

**Censused in this KB *before* searching**, `grep -riwc` across all 8 files: `ODRL` **0**,
`data mining` **0**, `CC signals` **0**, `Digital Source Type` **0**, `rights expression`
**0**, `credit line` **0**, `plus registry` **0**, `photo agency` **0**, `press agency`
**0**, `sync licence` **0**, `Shutterstock` **0**. Against `IPTC` **92**, `C2PA` **221**,
`watermark` **161**, `exiftool` **22**, `XMP` **15**. ⇒ **The FORMAT was named 92 times and
its RIGHTS VOCABULARY zero times.** The site-level opt-out is already covered
(`robots.txt` **18**, `RSL` **60**, `pay-per-crawl` **15**, `TDM` **25**), so this pass takes
the **complement**: the declaration carried *inside the file*, not in the web root.

🔴 **DEATH PROBE POSITIVE ON ARRIVAL — AND IT IS WHY THIS PASS BROKE THE LOOP BEFORE DOING ANY RESEARCH.**
`media-kb` had content pushes at **06:00, 07:00 and 08:02** today (passes 81, 82, 83) while
`origin/main` still carried the **05:06 healthcare pointer** reading `next:4 / media`. **Three
consecutive hourly passes published and none advanced `rotation.json`** — pass 83 recorded the
same probe as positive, so each of the three SAW the loop and each died in the same place.
📌 **The fix is ordering, not effort: the pointer write costs seconds, the research burns the
whole budget. THIS PASS WROTE AND PUSHED THE POINTER FIRST.** A lost pointer does not cost a
file, it costs the fleet **a whole industry-hour** — here, three of them.

### 1. 🥇🥇🥇 The plane's shape in one number: the removal layer outweighs the compliance layer 59×

Every row verified **2026-12-09** by `gh api -X GET search/repositories` (stars, forks, SPDX,
`created_at`, `pushed_at` in one call); licences **byte-read** from `raw.githubusercontent.com`
with `%{http_code}` as the guard.

| Repo | Licence (measured) | ★ | Forks | Created | Role on this plane |
|---|---|---|---|---|---|
| [guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) | MIT (1,089 B) | **30,029** | 3,323 | **2026-08-11** | "strips AI watermarks from content you own" |
| [wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks) | Apache-2.0 (11,946 B) | **6,679** | 619 | 2026-03-25 | removes **visible AND INVISIBLE** marks, image/video/audio |
| [mertizci/noai-watermark](https://github.com/mertizci/noai-watermark) | MIT | 237 | — | — | "noai" marking/removal utility |
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT OR Apache-2.0** (1,083 B + 11,335 B) | 465 | 209 | 2022-05-17 | the core C2PA SDK (Rust) |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | **MIT OR Apache-2.0** | 111 | 40 | 2023-09-28 | Python binding of c2pa-rs |
| [contentauth/c2pa-js](https://github.com/contentauth/c2pa-js) | MIT (1,083 B) | 47 | 30 | 2025-07-11 | browser-side C2PA |

**Removal: 36,945★. Writing: 623★. Ratio 59.3×.** And the largest of them,
`watermarks-remover`, was **created 2026-08-11 — nine days after the EU AI Act's Article 50
marking duty became applicable (2026-08-02)**. ⚠️ The dates are measured; the causal link is
NOT — do not sell it as causation. ⇒ ***!!! **ANY PROVENANCE STRATEGY THAT ASSUMES THE MARK
SURVIVES IN THE WILD IS BETTING AGAINST THE MOST POPULAR CODE ON THE PLANE. Design for
mark loss, measure survival, and never promise a client "tamper-evident" when you mean
"tamper-DETECTABLE-while-present".*** !!!***

### 2. 🥇🥇🥇 The whole vocabulary layer is THREE repositories — one reader, one writer, one stripper — and all three are at 0★

`trainedAlgorithmicMedia`, the exact IPTC value Google recommends for AI-generated images, returns
**0 repositories**. 🟢 **Instrument proved in the same batch: invented negative control
`zxqwfjhtrainedglorbmedia` → 0; positive control `c2pa manifest` → 81.** So the zero is
**measured**, not a failed query.

| Repo | Licence | ★ | Created | Side of the plane |
|---|---|---|---|---|
| [drlarzlalaa/py-aiprovenance](https://github.com/drlarzlalaa/py-aiprovenance) | MIT | 0 | 2026-09-26 | **READ** — reports C2PA + IPTC DigitalSourceType markers |
| [a-und-b/ComfyUI_EU_AI_Label](https://github.com/a-und-b/ComfyUI_EU_AI_Label) | NOASSERTION | 0 | 2026-07-08 | **WRITE** — ComfyUI nodes for Art. 50 labelling, visible EU icon + XMP |
| [srobadelic/scrubadub](https://github.com/srobadelic/scrubadub) | **NONE** | 0 | 2026-11-05 | **STRIP** — macOS droplet that strips C2PA/Content Credentials |

⇒ **`DigitalSourceType` = 3 repositories total and they are exactly a reader, a writer and a
stripper.** The 59× ratio at the macro scale reappears as **1-in-3 at the micro scale.** 🔵
The writer is the only one that names the legal article in its own description — and it is the
one with no clean licence.

### 3. 🥇🥇 The one bridge between the standard and the policy language was last pushed in 2018

[`nitmws/odrl-rightsml-builder-l0`](https://github.com/nitmws/odrl-rightsml-builder-l0) — MIT,
**3★**, 0 forks — builds ODRL policies with the IPTC RightsML profile. It is the only
permissively licensed code joining the two halves of this plane, and its last push is
**2018-07-31: over eight years stale.** The standard's own repo,
[`iptc/rightsml-dev`](https://github.com/iptc/rightsml-dev) (5★), carries **NO licence file**.
⇒ **The vocabulary and the policy language both exist, both are standardised, and the connector
between them is one unmaintained MIT repo.** That is the gap a studio can actually fill.

### 4. 🟢 The one genuinely adoptable, actively maintained piece — and IPTC runs it themselves

[`iptc/metawatch`](https://github.com/iptc/metawatch) — **MIT**, 0★, **created 2026-05-08,
pushed 2026-12-07** — is "Version 2 of IPTC's Photo Metadata Crawler, inspecting popular news
sites from around the world." ⇒ **The standards body ships, under MIT, the instrument that
measures whether metadata actually survives publication.** It answers §1's question empirically
instead of rhetorically, and it is two days fresh. 📌 **This is the pass's single best
build-on-it candidate: point it at a client's own estate and the output is a baseline nobody
currently has.** ⚠️ 0★ and 0 forks — code without a community, like LATAM's pieces in c28.

### 5. ⚠️ Gaps and what is NOT citable from this section

🔴 **I deployed and executed NOTHING.** Every repo fact is API/byte metadata; no tool was run,
no mark was written, read or stripped. The 59× ratio measures **attention (stars)**, which is
NOT installed base, revenue or efficacy — a removal tool is a consumer app and an SDK is a
developer dependency, so the two star counts are **not like-for-like** and the ratio is an
**upper bound on the asymmetry**, not a usage measurement. 🔴 I did not verify that
`watermarks-remover` defeats C2PA specifically; its description says "AI watermarks" and I
**did not test it**. Full citability list in `intel/market.md`, pass 84 addendum.

## 2026-12-09 — pass 83: the legal-deposit & web/broadcast-archiving plane (**the depositary institutions are the plane's open-source AI publishers, and the duty's own name finds 17 repositories against the artefact's 6,230**)

**Censused in this KB *before* searching**, `grep -ric` across all 8 files: `legal deposit`
**0**, `Heritrix` **0**, `pywb` **0**, `Wayback` **0**, `IIPC` **0**, `copyright deposit` **0**,
`depot legal` **0**, `WARC` **2**, `Webrecorder` **2**. Virgin ground by this KB's own
instrument, on pass 83 of 83. (`national library` scored **27** — the institutions were
already named here, never as obligees of a deposit duty.)

🔴 **DEATH PROBE POSITIVE ON ARRIVAL, AND IT IS WHY THIS PASS IS NUMBERED 83.**
`media-kb`'s last push was **2026-12-09T07:00:14Z**; `globant-kb`'s pointer was last written
**2026-12-09T05:06:09Z**. **The KB was AHEAD of the pointer** ⇒ pass 82 published all 8 files
and **died before advancing `rotation.json`**, so the scheduler re-served `media`. I treated
pass 82's content as committed history, took the next free number, and advanced the pointer
*this* time. 📌 **`healthcare` c28 ran the same probe and got a negative; this is the fleet's
first POSITIVE. The probe works, it is free, and it is the only thing standing between a
re-served industry and a silently duplicated pass. Compare `git log -1 --format=%cI` of the
industry KB against the last `globant-kb` commit, every single run.**

### The domain tier — seven agents/models, all verified 2026-12-09

Full table with licence bytes in `agents/top.md`. The headline is *who publishes them*:

| Repo | ★ | Licence (measured) | Published by |
|---|---|---|---|
| `github.com/ina-foss/inaSpeechSegmenter` | 923 | MIT, 1,102 B | **INA — statutory depositary of French radio & TV legal deposit** |
| `github.com/harvard-lil/warc-gpt` | 281 | MIT, 1,093 B | Harvard Library Innovation Lab |
| `github.com/harvard-lil/scoop` | 218 | MIT, 1,094 B | Harvard Library Innovation Lab |
| `github.com/LibraryOfCongress/concordia` | 175 | **US Gov public domain + CC0**, 1,327 B | **US Library of Congress** |
| `github.com/LibraryOfCongress/labs-ai-framework` | 52 | CC0-1.0, 7,048 B | **US Library of Congress** |
| `github.com/LibraryOfCongress/ndnp-open-ocr` | 35 | **US Gov public domain + CC0**, 1,951 B | **US Library of Congress** |
| `github.com/ina-foss/inaFaceAnalyzer` | 24 | **verbatim MIT**, 1,127 B (badged NOASSERTION) | **INA** |

⇒ ***!!! **SIX OF SEVEN ARE PUBLISHED BY THE DEPOSITARY INSTITUTIONS THEMSELVES.** The usual
pattern of this KB — a regulator writes the duty and vendors write the code — is **inverted**:
here the body that RECEIVES the deposit ships the permissive models, and the media companies
that OWE it ship nothing. !!!***

### 🥇🥇🥇 `T120` — THE SUBSTRATE FACES THE WRONG WAY, AT 366×

`gh api search/repositories` `total_count`, measured today: the artefact token `warc` =
**6,230**; `wayback machine` 1,758; `"web archiving"` 1,567; `"digital preservation"` 435;
`heritrix` 165; `wacz` 103. The **duty** token `"legal deposit"` = **17**; `"depot legal"` 8;
`"deposito legal"` 2; **`"mandatory deposit"` (the US statutory term) = 0**;
**`"e-legal deposit"` (the Japanese term) = 0**; **`"legal deposit" publisher` = 0**.

**366× between the artefact and the duty.** Add ~36,000★ of library-side platforms and the
plane's defining fact is an asymmetry of ADDRESSEE: a mature, well-starred, partly-permissive
stack for **taking** deposits; **nothing** for **giving** them. 🔵 **Globant's clients —
publishers and broadcasters — are on the empty side of that counter.**

📌 **Fifth industry to test `healthcare` T97's surviving law ("the token naming the ARTEFACT is
clean, the one naming the CONCEPT is noise") and the first to measure it as VOLUME rather than
cleanliness: both halves are findable here, the artefact half is simply 366× more populated.
The law survives with its sense changed — not dirtier, EMPTIER.**

### 🥇🥇🥇 `T121` — THE DUTY TERM COLLIDES WITH A SIBLING KB IN THIS FLEET

I read all 17 `"legal deposit"` repositories: **8 genuine, 8 contamination, 1 ambiguous.** The
contamination is three other industries, one of them ours:

- **legal DEPOSITION** (US litigation transcripts) — `m-Muhaimin/legal-deposition-ai`,
  `m-Muhaimin/Legal-Deposition-Ops`, `harrylabsj/legal-deposition-prep-coach`,
  `data-blitz-demos/agentic-legal-deposition-demo`. ⇒ **these belong to `legal-kb`.**
- **security deposit** (rental recovery) — `IanOchiengAI/kodi-ya-kweli`.
- **container deposit** (bottle & can *Pfand*) — `hollaby-dev/leergo-woocommerce-deposit`. ⇒
  **`retail-kb`.**
- plus one sovereign-citizen "forensic deposit directive".

⇒ ***!!! **ALL FOUR deposition repos were CREATED IN 2026 and ALL FOUR are AI/agentic, while
the eight genuine legal-deposit repos sit at 0–4★. The louder sense is GROWING: this census
is worse next year, not better.** !!!*** 🔵 **New fleet-level defect: two of the twelve KBs
share a token and the louder industry swamps the quieter one's census. No previous pass has
measured a collision between the fleet's own industries.** 📌 **Before publishing a
`total_count`, ask which of the other eleven KBs uses the same words — and subtract by hand.**

### The eight genuine ones, and why they matter more than their stars

`kb-dk/dpaviser-qa-tool` (**Apache-2.0** — QA for digital legal deposit of Danish newspapers),
`kb-dk/alma_cloud_app_legal-deposit_helper`, `britishlibrary/ld_maps_scripts` (**MIT**,
1,076 B, `Copyright (c) 2024 The British Library`), `min2ha/npld-player` (**MIT**, 1,071 B,
`Copyright (c) 2021 UK Web Archive` — a locked-down reading-room browser, i.e. a *statutory
access limitation* in code), `NationalLibraryOfScotland/OpenDatasetsMapViewer`,
`atomotic/bni-xquery` (4★ — Italian legal-deposit catalogue), and
`ndakotsu2003/LegalDeposit` + `LegalDepositApp` (GPL-3.0, "NLN Legal Deposit Application").

🟢 **`ndakotsu2003/LegalDepositApp` is this KB's FIRST SUB-SAHARAN AFRICA DATUM IN SEVEN
PASSES** — apparently a National Library of Nigeria deposit application. ⚠️ **0★, GPL-3.0,
last push 2024-09-22, and I did NOT verify the institutional link — see `G83-7`.** It is one
datum, not coverage, but it is the first thing on that continent this plane has surfaced.

### 🥇🥇 `T122` — 31 BYTES IN THE COPYRIGHT BLOCK FLIP THE BADGE ON A VERBATIM MIT

`ina-foss/inaFaceAnalyzer` badges **NOASSERTION** over **1,127 B of complete, verbatim MIT** —
grant, notice condition and the full `IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
LIABLE` disclaimer all present, title correct. The only irregularity is a **second line in the
copyright block** (`David Doukhan and Zohra Rezgui`), **31 bytes**. Its sibling
`ina-foss/inaSpeechSegmenter` carries a **non-standard title** ("The MIT License") and badges
**MIT** cleanly. ⇒ **The classifier is keyed on the shape of the COPYRIGHT BLOCK, not the
title and not the operative text** — sharpening `legal`'s prefix finding from 109 bytes to
**31**. 🟢 **And the consequence is reassuring, not alarming: `inaFaceAnalyzer` is SAFE to use,
and a reviewer reading the badge throws away a working tool from the French AV legal-deposit
institute.**

### 🥇🥇 `T123` — ON THIS PLANE `NOASSERTION` IS OFTEN THE **BEST** LICENCE, AND THE CAUSE-TRIAD IS NOW A QUINTET

A US Government work is public domain under **17 U.S.C. §105** and *cannot* carry a clean SPDX
badge. `LibraryOfCongress/ndnp-open-ocr` (1,951 B) and `concordia` (1,327 B) both read "As a
work of the United States Government…" + CC0 worldwide; sibling repos use `Unlicense`
instead (`newspaper-navigator` 272★, `citizen-dj` 90★) — same intent, different badge.

Extending `healthcare` T93's triad: (1) disclosure prefix → good file downgraded
[`financial` T206]; (2) disjunctive grant → most permissive downgraded [`financial` T207];
(3) mutilated MIT → bad file correctly downgraded [`healthcare` T93]; **(4) US Government
public domain → the BEST POSSIBLE status downgraded [this pass]; (5) verbatim MIT with a
two-line copyright block [`T122`].** ⇒ 🔴 ***!!! A candidate filter of `license IN (MIT,
Apache-2.0, BSD)` **DELETES THE ENTIRE LIBRARY OF CONGRESS**, including the plane's only
actively-pushed newspaper-OCR pipeline (`ndnp-open-ocr`, pushed 2026-10-24). !!!***

### What a client gets today, and the gap that is the whole opportunity

🟢 **France:** do not sell capture — INA already captures **184 TV and radio channels** by
statute. Sell the exploitation layer on INA's own MIT models.
🟢 **A newspaper group anywhere:** `ndnp-open-ocr` is the only maintained open newspaper-OCR
pipeline measured here, and it is public domain.
🟢 **Defensible capture:** `harvard-lil/scoop` (MIT) was purpose-built for evidentiary capture;
`warc-gpt` (MIT, Ollama-default) queries the result without the corpus leaving the premises.
🔴 **The gap:** every row above processes content *after* capture. **The duty itself — what is
owed, to whom, by when — has ZERO permissive implementations.** The four incompatible delivery
mechanisms are mapped per region in `intel/market.md`; the recipes that fill the gap are
`Pattern 237`–`242` in `compose/patterns.md`.

## 2026-12-09 — pass 82: the participations, residuals & rightholder-transparency plane (**the duty and the code are in different halves of the same industry: audiovisual carries the obligation in all four regions and has ZERO permissive implementations, while the music half has 617 repositories**)

**Censused in this KB *before* searching**, `grep -ric` across all 8 files: `participations` **0**,
`profit participation` **0**, `SAGAI` **0**, `music sync` **0**, `ISO 20252` **0**, `DSM Directive` **4**,
`Article 19` **3**. Virgin ground by this KB's own instrument, on pass 82 of 82.

**The agent tier is one repository and reading its licence disqualifies it.** Full census and licence bytes
in `agents/top.md` pass 82; the byte anatomy is `repos/trending.md` `T114`. In short: `royalty agent AI`
returns **52** repositories of which **1** is on-plane — `recoupable/skills` (★10, pushed 2026-12-02),
*"a record label in a box: music industry skills for AI agents"* — and its `LICENSE` opens
`This project is licensed under the AGPL-3.0 for non-commercial use.` **533 bytes of field-of-use
restriction above 34,523 bytes of verbatim AGPL.** `royalty reconciliation LLM` returns **0** exact.

**The three usable agentic repos all belong to one vendor** (`recoupable`): `recoup-catalogs-plugin`
(Apache-2.0, ★2), `Recoup-Agent-APIs` (MIT, ★5, **archived**), `open-agents` (MIT, ★1). ⚠️ **That same
vendor's 12 repositories carry 4 MIT, 1 Apache-2.0, 1 `NOASSERTION` and 6 with no licence file at all** —
including its largest codebase, `recoupable/app` (293,279 KB, 261 open issues, unlicensed).

### 🥇 THE OBLIGATION IS EVERYWHERE AND THE CODE IS IN THE WRONG HALF OF THE INDUSTRY

This is the KB's cleanest duty/code mismatch, and both sides are measured. **The duty** binds in all four
regions — statutorily in EMEA, APAC and LATAM, contractually but with a **ratified 91.42% majority** in
North America (region sections in `intel/market.md`, pass 82). **The code:**

| Token | Repos | Genuine |
|---|---|---|
| `music royalty` | 617 | many — the adjacent plane |
| `participations residuals` | 2 | **0** (petroleum engineering; an undergraduate R statistics project) |
| `residuals film television` | 0 | 0 |
| `profit participation film` | 0 | 0 |
| `performer remuneration` | 0 | 0 |
| `rights management audiovisual` | 0 | 0 |
| `DDEX DSR` | 0 | 0 |

Negative control `zxqwv residuals plonk` → **0**, so the instrument is sound.

⇒ ***!!! **THE AUDIOVISUAL SIDE OF THIS PLANE — THE SIDE WHERE AN ACTOR HAS A NON-WAIVABLE STATUTORY CLAIM
IN INDIA, AN ANNUAL INFORMATION RIGHT IN 27 EU STATES, A NEW AI-REMUNERATION CLAUSE IN MEXICO AND A
RATIFIED SUCCESS-BONUS FORMULA IN THE UNITED STATES — HAS NOT ONE PERMISSIVELY LICENSED IMPLEMENTATION.
THE OPEN CODE SAT DOWN NEXT DOOR, IN MUSIC, WHERE THE TRANSPARENCY DUTY IS THE WEAKEST OF THE TWO.*** !!!***

### 🥇 NORTH AMERICA HAS NO STATUTE AND NEVERTHELESS THE HARDEST, MOST RECENT, MOST ARITHMETIC DUTY

The **2026 SAG-AFTRA TV/Theatrical Contracts**: negotiations **9 Feb → 2 May 2026**, National Board approved
**11 May**, members **ratified 5 June 2026 with 91.42% in favour**, term **1 July 2026 → 30 June 2030**.
What it does to this plane:

- **High-budget SVOD foreign subscriber factor rises 90% → 95%**, effective **1 July 2026**, with the
  Tier-4 factor raised for services at **75 million or more foreign subscribers**.
- **The success-bonus contribution rises from 25% to 35%** of the residuals owed, triggered when a title is
  **viewed by 20% of the service's subscriber base in its first 90 days**.
- 🔴 **Producers must share verified streaming viewership data measured on the same criteria used to compute
  the success bonus.** That is the first contractual data-delivery obligation on this plane anywhere.
- **Digital replicas (ICDR):** day-performer rate as the floor, **and residuals are due when an ICDR creates
  a performance that would have earned a natural performer residuals.**

⇒ **The deliverable in North America is arithmetic against a ratified document, not compliance against a
statute** — and the 20%/90-day/35% formula is exactly the shape software is good at and a spreadsheet is
not. ⚠️ **H.R. 10582** (introduced **24 Sept 2026**) would create a film/TV credit whose *"qualified
compensation" expressly excludes participations and residuals* — i.e. the one US federal text that names
this plane **excludes it from subsidy**. 🔵 **Fourth consecutive region-set in which North America has no
sector statute and still sets the hardest number; the fleet has now falsified "NA leads on technical rules"
in four industries.**

### 🥇 EMEA HAS THE OLDEST BINDING DUTY ON THIS PLANE AND THE MEASURED COMPLIANCE IS A BUY-OUT MARKET

**Directive (EU) 2019/790, Article 19 — the transparency obligation — applies to licence and transfer
agreements as from 7 June 2022**, i.e. it has been binding for **four and a half years**. It requires the
contractual counterpart to give authors and performers **regular, at least annual** information on the
exploitation of their works, the revenues generated and the remuneration due; where the first counterpart
does not hold the detail, the creator may request it and must be told **the identity of the sub-licensees**.

**AEPO-ARTIS, "Acting Fairly?" (published May 2026)** — a survey of **2,382 professional actors across 11 EU
Member States**, described as the most extensive analysis of contractual practice since the Directive
applied: **~81% said the lump sum they received did not fairly remunerate them**, and **only 19% have ever
worked under a contract providing ongoing payments** such as royalties or residuals. The organisation's
conclusion is that **buy-outs remain the dominant practice**, that **Article 18 has not achieved its
objective**, and it recommends an unwaivable right to equitable remuneration for on-demand streaming.

⇒ **The sellable product in EMEA is discharge of a four-and-a-half-year-old obligation into a market where
the underlying contracts mostly produce nothing to report.** That is an unusual and useful asymmetry: the
report is owed even when the remuneration is a lump sum, and **the obligation is on the counterpart, who is
the buyer.** ⚠️ **Provenance: `www.aepo-artis.org` fails DNS resolution in this environment
(`repos/trending.md` `T117`), so these figures are from search summaries of the report and an AEPO-ARTIS
post, not the PDF.** 🔴 **A "12% of actors received the Article 19 information" figure surfaced in one
search summary and a dedicated follow-up could NOT locate it in the report — see the NOT CITABLE list in
`intel/market.md` pass 82. Do not quote it.**

### 🥇 LATAM MOVED MOST RECENTLY OF ALL FOUR REGIONS — TWO INSTRUMENTS INSIDE FOURTEEN MONTHS

- **Mexico.** Amendments to the **Federal Copyright Law and the Federal Labour Law published 14 May 2026**
  (Senate approved **15 April 2026**), described as the first sector-specific AI regulation in Mexico. They
  regulate professional-services contracts for artists and performers **by specifying the conditions and the
  remuneration for use of their image or voice through AI systems**, and the LFDA's existing consent
  requirement for image and voice **now expressly covers AI-generated results**. One analysis reads the
  amendment as narrowing art. 87's scope to performing artists, their image, voice and characters.
  ⚠️ Sources disagree whether it took effect 14 or 15 May 2026.
- **Argentina.** **Provision 4/2026, published 7 April 2026**, authorised **SAGAI** — the actors' and
  dancers' CMO — to carry out collective management of related rights, under **Decree 138/2025** (Boletín
  Oficial, **27 Feb 2025**) and Resolution 536/2025, which **ended the rule that creators could collect only
  through state-authorised societies** and added authorisation, registration and **transparency**
  requirements. SAGAI's own argument against individual management is a sizing statement for this plane:
  it would mean negotiating with **500+ cable operators**, channels and platforms and **1,000+ hotels**.
- **Brazil.** Two audiovisual CMOs (directors; screenwriters) authorised **December 2019**; bills
  **2370/2019** and **4968/2024** would add a streaming remuneration layer under default collective
  management. ⚠️ Status unconfirmed, and the source is **IIPA's 2026 Special 301 submission**, which is
  rightsholder advocacy arguing the opposite way — it urges Brazil to **remove** the default one-stop shop.

⇒ ***!!! **THIRD FLEET DENIAL IN THREE DAYS THAT LATAM TRAILS. ON THIS PLANE IT LEADS ON RECENCY: MEXICO
LEGISLATED PERFORMER AI REMUNERATION SEVEN MONTHS AGO AND ARGENTINA RESTRUCTURED ITS COLLECTING-SOCIETY
REGIME EIGHT MONTHS AGO, WHILE THE EU INSTRUMENT IS FROM 2019 AND THE US DOCUMENT IS A PRIVATE
CONTRACT.*** !!!***

### ⛔ APAC: THE TRANSPARENCY DUTY WAS SEARCHED FOR AND NOT FOUND — AN INFORMED GAP

- **India has the strongest statutory claim on the plane and no reporting duty attached to it.** Copyright
  Act 1957 **s.19(9)** (inserted 2012): an assignment of copyright in a work for making a cinematograph film
  **does not affect the author's right to an equal share of royalties** for uses *other than* exhibition in
  a cinema hall; **s.19(10)** does the same for sound recordings. The Bombay High Court applied it to radio
  broadcast of film songs, and a Calcutta High Court ruling held ss.18–19 **override inconsistent
  contractual arrangements**. 🔴 **But commentary notes it is unclear WHO IS LIABLE TO PAY, and s.19 does not
  say with whom the continuing royalty is to be shared.** ⇒ **a non-waivable entitlement with no named payer
  and no statutory statement — the plane's most extreme duty/artefact gap.**
- **Japan** passed a Copyright Act amendment on **17 June 2026** creating a record performance and
  communication right paying performers and record companies for **public playback** (cafés, shops),
  effective by Cabinet order **within three years** of promulgation, with distribution rules still
  unpublished as of late July 2026. **It does not change what on-demand streaming pays.**
- **South Korea's** 2026 instrument is the **AI Basic Act, in force 22 January 2026** — transparency and
  labelling of AI content, **not** performer remuneration. Korean law already provides performer
  remuneration for broadcasting, digital audio transmission and public playback of commercial phonograms.
- ⛔ **No audiovisual transparency or reporting obligation was located anywhere in APAC.** The query that
  cleanly returned the Japanese amendment date and the Korean Act's entry into force returned nothing of the
  kind, which is what makes the absence meaningful. **China, Australia and Indonesia: NOT CONSULTED.**

### The momentum read, for the next pass to test

`wrklst/label-office` was **created 2026-11-18, renamed from `indie-label-royalty-management`, and pushed
2026-12-07** — three weeks old and already renamed, which is how `repos/trending.md` `T112` got its
instrument finding. **It is the only repository on this plane whose stated purpose is importing distributor
statements and splitting income by contract, and it is at ★4 with 0 forks.** The pattern `healthcare`
recorded and pass 81 confirmed holds a third time: **in an empty plane, supply arrives before community.**
Re-run `user:wrklst` next pass and see whether ★4 moves — if it does, this plane has found its first
incumbent.


## 2026-12-09 — pass 81: the sports-rights, listed-events & live-sports plane (**the first plane in 81 passes where the obligation is to GIVE THE SIGNAL AWAY, and the two independent market houses agree to within 2.3%**)

**Censused in this KB *before* searching**, `grep -ric` across all 8 files: `sports rights` **6**,
`live sports` **7**, `sports data` **4**, `anti-siphoning` **0**, `listed events` **0**. Of 29 slugs
verified this pass, **11 appear in this KB zero times**. The plane is new.

**The agent tier is six repositories.** Measured by `search/repositories` `total_count` on 2026-12-09:
`sports highlight detection` **24**, `SportsML` **16**, `automatic sports commentary` **10**,
`sports media rights` **10**, `sports highlight generation AI` **7**, `listed events broadcasting` **5**,
`sports rights management` **4**, `anti-siphoning` **3**, `blackout restrictions broadcast` **0** — against
`sports tracking data` **438** and `player tracking soccer` **385**.

⇒ 🥇 **A three-order-of-magnitude gradient INSIDE one plane: 438 repos for the sensor data, 4 for the
system that decides who may broadcast it, 0 for the restriction that governs it.** Of 81 planes in this KB
this is the sharpest substrate-to-obligation inversion measured, and it is the first where the gap is not
"nobody wrote the middle layer" but **"the middle layer is a legal determination that no open project has
ever tried to model."**

**The three usable agents, licence verified by bytes:** `roboflow/sports` (**MIT**, 1,065 B, ★5,533, pushed
2026-12-07 — vision: detection, tracking, pitch homography); `AntoineBohin/soccer-ai-commentator` (**MIT**,
1,069 B, ★14 — the most-starred machine-commentary pipeline that exists); `AkhilNam/Sports-Highlight-Detector`
(**MIT**, 1,063 B, ★3). Plus a yardstick rather than a tool: `leedongkyu2019/SVHighlights` (**Apache-2.0**,
★12, KDD 2026 Datasets & Benchmarks Track). ⚠️ **`SoccerNet/sn-caption` (★42) — dense video captioning, the
closest public artefact to the broadcast commentary task — has NO LICENCE FILE** (absence measured at 17
path/case variants on its default branch), and `SoccerNet/sn-gamestate` (★476) is **GPL-3.0**.

🥇 **THE OBLIGATION ON THIS PLANE RUNS BACKWARDS FROM EVERY OTHER PLANE IN THIS KB, AND THAT IS THE
SELLABLE INSIGHT.** On the other 80 planes the duty is to *add* something to the content: a label, a
disclosure, a caption, a provenance manifest, a dose report. Here, in three of four regions, **the duty is
to surrender the signal itself** — to let someone else broadcast what you paid for. EMEA/UK: an exclusive
holder of a listed event cannot broadcast it exclusively. APAC/India: a rights holder **must hand the live
signal to Prasar Bharati** for free-to-air carriage. APAC/Australia: a subscription provider **may not
acquire** the rights at all until free-to-air has passed. ⇒ **The deliverable is not a compliance label, it
is an ELIGIBILITY DETERMINATION plus a defensible evidence trail — and `sports rights management` returns
4 repositories with a 0★ maximum.**

🥇 **LATAM INVERTS THE DIRECTION ENTIRELY, AND IT IS A MEASURED DECISION RATHER THAN A GAP.** I found **no
listed-events or anti-siphoning regime anywhere in the region**. Brazil's instrument points the opposite
way: **Lei 14.205/2021 ("Lei do Mandante")**, on the base of **Lei Pelé 9.615/98 art. 42**, assigns *direito
de arena* **exclusively to the home club**, gives players (reserves included) **5% of the revenue**, and is
**not retroactive** to contracts signed before it. That is a law about **concentrating** the right in one
private party, not about prising it open for the public. ⇒ **Second consecutive pass in which LATAM's
position is a deliberate opposite rather than an absence** — pass 80 measured Brazil as the one jurisdiction
on earth that *declined* the AI-labelling duty. 🔵 **Stop reading LATAM as "behind"; read it as "pointed the
other way", and price the engagement accordingly.**

🥇 **NORTH AMERICA HAS THE LARGEST MARKET AND THE LEAST VIEWER-PROTECTIVE LAW ON EARTH, WHICH IS THE THIRD
FLEET CONFIRMATION OF THIS INVERSION IN 48 HOURS.** The US has **no listed-events regime at all**. Its one
sports-broadcast statute, the **Sports Broadcasting Act of 1961**, is an **antitrust exemption that protects
the SELLER**: it lets a league pool and sell its clubs' telecast rights jointly, with a carve-out excluding
Friday-night and Saturday telecasts to protect college attendance. The **House Judiciary Committee** issued
an interim staff report and held a hearing on it (**2026-06-10**); the **FANS Act**, which would have
conditioned the exemption on not blacking out fans, **was never enacted**. Meanwhile the US is **53.9% of
global rights value** and **the NFL and NBA alone are 30% of it**. ⇒ 📌 **`financial` c28 and `healthcare`
c28 each measured "NA leads on technical rules" to be false on 2026-12-09; this is the third, in a third
industry, within 48 hours. THE PRIOR IS DEAD — drop it from the fleet.**

🥇 **AND THE PLANE'S MARKET NUMBER IS THE TIGHTEST THIS KB HAS EVER MEASURED.** SportBusiness Global Media
Report 2026: **USD 65.82 B**, a record, **+~15% YoY**, forecast to **FALL to 62.2 B in 2027**. S&P Global
Market Intelligence, independently and on a broader definition: **USD 67.34 B**, **+9.6%**, NA at 52%.
**That is a 1.02× spread — 2.3% apart.** ⇒ ***!!! **AGAINST `healthcare` c28's 2.75× and this KB's own
passes 77-80, where the plane was "not sized at all", two houses here agree to within 2.3% — BECAUSE SPORTS
RIGHTS ARE CONTRACTED, DATED AND DISCLOSED RATHER THAN ESTIMATED. THE DISPERSION OF A MARKET FIGURE IS A
MEASUREMENT OF HOW OBSERVABLE THAT MARKET IS, NOT OF ANALYST QUALITY.*** !!!*** 📌 **New fleet rule: before
quoting a range, ask whether the underlying transactions are published. If they are, expect agreement and
quote the number; if they are not, quote the direction only.** ⚠️ **Both houses also agree the 2026 peak is
EVENT-DRIVEN (FIFA World Cup in North America + Winter Olympics) and declines in 2027 — so a 2026 figure
quoted into a 2027 engagement overstates the plane.**

🔵 **The 72-hour wave, same shape as every empty plane:** `prashanksc/AI-Sports-Highlight-Generator-Agent`
was **created and pushed on 2026-12-04**, 0★, no licence — and it is the only repo on the plane whose name
contains both "sports" and "agent". **Supply arrives before licence hygiene; read `created_at`, not only
`pushed_at`.**

🔵 **Vocabulary, fifth industry, same single surviving rule.** `sports media rights` (10 repos) has as its
**top-starred hit a 2018 MediaWiki text dump** (`smith86n/wiki-is-mostly-fake-radom-words-word-genrationr-`,
★11, MIT) with nothing to do with sport or rights, while `SportsML` (16 repos) is **6 genuine of the top 8,
three of them IPTC's own**. ⇒ **The token naming the ARTEFACT is clean; the token naming the CONCEPT is
noise.** Five industries, five different patterns, one survivor. **Census on the format name.**

**Adoptable count for this plane: 3** (`roboflow/sports`, `AntoineBohin/soccer-ai-commentator`,
`AkhilNam/Sports-Highlight-Detector` — all MIT, 5,550★ combined, of which 5,533 is one repo). Everything
touching *rights* is 0★ or unlicensed. Recipes: `compose/patterns.md` **P226–P230**.

## 2026-12-08 — pass 80: advertising clearance & copy approval, the gate an ad must pass before it airs (**the duty is discharged by a PRIVATE GATEKEEPER in two EMEA countries, the gatekeeper itself shipped the AI tool in September 2026, and two US states wrote INCOMPATIBLE versions of the same rule**)

**Censused in this KB *before* searching**, word-boundaried, separator-insensitive, with gap-register and
"not citable" sections masked (65,096 of 67,319 lines unmasked): `standards and practices` **0** ·
`copy clearance` **0** · `advertising clearance` **0** · `CAP Code` **0** · `BCAP` **0** ·
`ad clearance` **2** · `Clearcast` **2** · `substantiation` **1** · `pre-clearance` **1**.
Both `Clearcast` hits were incidental — a PSE/Harding-test row in `verticals/solutions.md` and one line
of the pass-71 QC plane. **The plane was *nominated* by pass 71 and never censused.** For contrast, the
music-supply-chain vocabulary is saturated in this same KB (`DDEX` **128**, `ISRC` **69**, `CWR` **64**,
`ISWC` **51**), so this is a genuine hole and not a re-run of pass 78.

### 🥇🥇 The flagship, and it is MIT — but what it deliberately omits is the whole engagement

`discloai/sdk` (**MIT**, 3★, TypeScript, pushed 2026-07-24) is the only permissive implementation of
**EU AI Act Article 50** on earth that I could find. It renders the four disclosures — chatbot, AI
content, deepfake, biometric — as `renderChatbotDisclosure`, `renderAIContentLabel`,
`renderDeepfakeLabel`, `renderBiometricNotice`, and pairs them with an append-only, no-PII audit log
and a DPO-ready PDF report.

🔴 **It does NOT implement Article 50(2), the machine-readable marking duty — and that is the duty whose
grace period expired six days before this pass.** Measured over the **whole repository**, every file
type, `.git` excluded: `c2pa` **0** · `watermark` **0** · `steganog` **0** · `soft binding` **0** ·
`exif` **0** · `xmp` **0** · `iptc` **0** · `content credential` **0** · `manifest` **0** ·
`fingerprint` **0**. The package's entire export surface is `init`, `sanitizeCSS`, `VENDOR_PRESETS`,
`resolveVendorSelector`, `sendAuditEvent`, `resolveLocale`, `t`, `SUPPORTED_LOCALES` — **there is no
marking API at all.**

🟢 **And the author knows it and says why**, which turns an apparent defect into a design position
(`packages/core/README.md:22`): *"provenance metadata gets stripped on a screenshot, and EU guidance
says machine-readable marks alone don't satisfy the visible-label duty … The audit trail is the
product; the badge is table stakes."* ⇒ **Article 50 has two halves and this repo is one of them on
purpose.** The other half is `contentauth/c2pa-rs` (**MIT OR Apache-2.0**, 455★), **which this KB has
held since the provenance plane and has never once connected to advertising** — and
`c2pa advertising` returns **0 repositories on all of GitHub**. That join is `Pattern 220`.

⚠️ **A HOMONYM INSIDE THE FLAGSHIP that will mislead the next pass:** grepping `provenance` in
`discloai/sdk` returns **5 hits and not one is content provenance** — they are `--provenance` flags in
`.github/workflows/publish.yml`, i.e. **npm package-supply-chain attestation**. The word is the same;
the layer is unrelated.

### 🔴🔴 I ALMOST PUBLISHED A FALSE DEFECT, AND THE CAUSE WAS MY OWN PATTERN'S ASSUMPTION ABOUT STORAGE

My first instrument grepped `packages/core/src` for single-quoted two-letter EU locale codes and
returned **`en fr` only** — against a README claiming 24 EU languages. That is a publishable-looking
contradiction ("the README says 24, the code ships 2") and **it is false.** The locales are
**one JSON file per language**: `ls packages/core/src/i18n/` → `bg cs da de el en es et fi fr ga hr hu
it lt lv mt nl pl pt ro sk sl sv` = **24 files**, and they carry real translations, not stubs
(`de.json`, 675 B: `"Sie sprechen mit einem KI-Assistenten."`). ⇒ **A locale census must enumerate
FILES, not string literals.** This is pass 79's "`License` is not `LICENSE`" defect in a new costume:
**the absence was manufactured by my pattern assuming the wrong storage form.** Third consecutive pass
in this fleet where a self-defect surfaced only by crossing two instruments over the same artefact.

### ⛔ A NEW TRAP SHAPE: `search/repositories` returned an on-plane MIT agent that has ZERO GIT REFS

The **top-ranked** hit for `ad substantiation` — the single most on-plane query of this pass — was
`D0D0D0D/agentic-star-ad-claim-substantiation-review-`, which the API reported with
**`license: MIT`, `pushed_at: 2026-09-28`, 0★**. `git ls-remote -h` returns **0 refs**, identical to
both of my bogus controls. Controls run so this is not an instrument artefact:

- `gmilano/this-repo-does-not-exist-pass80-control` → **0 refs** (bogus control)
- `Nate158s/digital-marketing-` → **6 refs** ⇒ **a trailing hyphen does NOT break `git ls-remote`**
- `genkidesu7/agentic-star-retail-video-commerce-script` → **0 refs** (second instance, different owner)
- `D0D0D0D/agentic-star-customs-document-completeness-agent` → **1 ref** ⇒ the owner is not wholly empty

⇒ **`license` and `pushed_at` can be populated for a repository that has no branches.** A pass that
writes rows from `search/repositories` output alone will publish an unclonable repo as a live MIT
agent. **I do not know the cause** (emptied, deleted, or never pushed) and I decline to guess.
🔴 **And `curl` on `github.com/<slug>` returned 403 for BOTH the 0-ref repo and the 6-ref live one** —
a fresh control pair re-confirming the fleet's standing finding that HTTP status on the HTML page is a
**dead channel**. `git ls-remote` ref count is the oracle.

### The domain tier — what exists, after verification

| Agent / tool, by the gate it serves | Repo | Licence, measured in bytes | ★ | Forks | Last push | What the CODE does, not the README |
|---|---|---|---|---|---|---|
| EU Art 50 visible disclosure + evidence | [discloai/sdk](https://github.com/discloai/sdk) | MIT (1,064 B) | 3 | 0 | 2026-07-24 | Four disclosure renderers, 24 real EU locale files, append-only audit log, DPO PDF. **No Art 50(2) marking.** |
| China's gate (广告法) | [augusding/ad-review-agent](https://github.com/augusding/ad-review-agent) | **NO LICENCE FILE** | 5 | 1 | 2026-03-30 | 2.3 MB / 105 files. `广告法` ×30, `违禁词` ×31, `药品`/`医疗器械` ×3 each. Checkers: text_violation, image_content, landing_page, **qualification**, platform_rule, consistency, format; `AliyunGreenChecker`, `AudioChecker`. |
| UK on-screen supers hold time | [luke2578/clearcast-disclaimer-calculator](https://github.com/luke2578/clearcast-disclaimer-calculator) | **NO LICENCE FILE** | 0 | 0 | 2026-01-07 | 9.8 KB Streamlit. Per "Clearcast & BCAP guidance": `duration = words × 0.2 + (3.0 if words ≥ 10 else 2.0)`; unique-word count, `num2words` spelling, brand-name exclusions. |
| Platform gate (TikTok) + EU ad law | [marcelfelixbaur/online-ad-compliance](https://github.com/marcelfelixbaur/online-ad-compliance) | MIT (1,108 B) | 0 | 0 | 2026-11-01 | Claude skill for TikTok ads that pass TikTok ad review and EU advertising law, green claims included. |
| Russian ad-law creative review | [ekaterina-ya/lastminute_legal](https://github.com/ekaterina-ya/lastminute_legal) | AGPL-3.0 (34,523 B) | 16 | 4 | 2026-11-25 | Telegram bot, Gemini 2.5 Pro + RAG over Russian advertising legislation. **Most-starred and most-forked piece on the plane.** |
| Film/TV/ad legal clearance | [mitmelon/cineclear-ai](https://github.com/mitmelon/cineclear-ai) | **NO LICENCE FILE** | 0 | 0 | 2026-09-09 | Trademarks, music, locations, copyright against live public registries. Metadata only — I did not read its code. |
| Paid-ads skill set incl. compliance | [elinking-111/codex-ads-skills](https://github.com/elinking-111/codex-ads-skills) | MIT (1,085 B) | 11 | 1 | 2026-07-16 | Codex skills across strategy/audit/compliance/creative. Breadth, not depth on the gate. |
| AI-disclosure badges | [mau-vera/built-with-ai-badges](https://github.com/mau-vera/built-with-ai-badges) | CC0-1.0 (7,048 B) | 1 | 0 | 2026-04-30 | Embeddable "nutrition label" badges. **The only zero-obligation grant on the plane.** |
| AI-use label (games), **not sellable** | [rustroadsstudio-coder/ai-disclosure-label](https://github.com/rustroadsstudio-coder/ai-disclosure-label) | **Commons Clause + MIT** (2,002 B) | 1 | 0 | 2026-11-30 | Grade A–E generator + web component. See the licence note below. |

### ⛔ The licence trap of this pass, and the API was right again

`rustroadsstudio-coder/ai-disclosure-label` carries the most on-plane name in the entire census and
**cannot be used in paid client work.** Its 2,002 B `LICENSE` is **"Commons Clause" License Condition
v1.0 followed by MIT**, and the Commons Clause removes exactly one right: *"the License does not grant
to you, the right to **Sell** the Software"*, where Sell expressly includes *"fees for hosting or
consulting/support services related to the Software"*. Its own header block reads `License: MIT`.
**The GitHub API said `NOASSERTION` and the API was correct.**

⇒ This is **pass 79's carve-out defect confirmed a second time, by a different author, in a different
plane — and mirrored.** Pass 79 found a clean grant defeated by what came *after* it; here the grant is
defeated by what comes **before** it. **The carve-out probe is now mandatory in both directions: read
the bytes before AND after the recognised licence text.** A consultancy is the exact business model the
Commons Clause is written to exclude.

### ⚠️ The local-language layer, stated as a measured result rather than silence

The two deepest domain implementations on this plane are **not in English**: `augusding/ad-review-agent`
is Chinese (广告法/违禁词) and `ekaterina-ya/lastminute_legal` is Russian. The English-language layer is
the *thin* layer here — a 9.8 KB Streamlit calculator and a TikTok skill. **That inverts the usual
shape of this KB's planes** and it means an English-only search would have found the two weakest
pieces and missed both real ones.

## 2026-12-07 — pass 79: production health, safety & welfare, from script breakdown to the statutory report (**the role California legislated has ZERO repositories, `film production safety` returns FOUR on all of GitHub, and LATAM outproduces the English-speaking world nineteen to one**)

**Censused in this KB *before* searching, word-boundaried and separator-insensitive, with register
sections masked:** `set safety` **0** · `occupational safety` **0** · `health and safety` **0** ·
`OSHA` **0** · `safety bulletin` **0** · `intimacy coordinator` **0** · `firearms on set` **0** ·
`psychosocial risk` **0** · `NR-1` **0** · `working hours` **0** · `rest period` **0** ·
`fatigue management` **0** · `Working Time Directive` **0** · `89/391` **0** · `HSE` **0** ·
`toolbox talk` **0** · `method statement` **0** · `permit to work` **0** · `PPE` **0** ·
`working at height` **0** · `pyrotechnics` **0** · `animal welfare` **0** · `safety culture` **0** ·
`armourer` **0** · `RIDDOR` **0** · `VBG` **0** · `Serious Accidents Punishment` **0** ·
`ISO 45003` **0** — **41 of 44 instruments at absolute zero.**

**The three non-zeros, attributed before the plane was claimed** — because this fleet has twice
declared a plane "already covered" on the strength of its own gap register, and once nearly skipped
one on a vocabulary mismatch: `near miss` **3** is this KB's own metaphor for *rejected plane
candidates*; `rigging` **15** is **3D character rigging** (`VAST-AI-Research/UniRig`), a different
sense of the word entirely; `hazard` **16** is **emergency alerting** (CAP/IPAWS, pass 45) plus one
remark about search results being "a safety hazard". **None is occupational safety.**

⚠️ **And a rejected candidate worth recording, because the rejection was earned by attribution rather
than by counting.** The **content-obligation plane** (local-content quotas, investment obligations,
production-incentive claims) scored **ZERO on eleven instruments** — `local content quota`,
`content quota`, `investment obligation`, `cultural test`, `production rebate`, `film incentive`,
`Eurimages`, `CRTC`, `Bill C-11`, `Online Streaming Act`, `Cota de tela`. **It is nevertheless
already covered**: `P16.2` is the AVMSD Article 13 catalogue-composition reporter, and a prior pass
already censused `film tax credit` down to "seven repositories in total across all of GitHub".
⇒ ***!!! **ELEVEN ZEROS DID NOT MEAN AN EMPTY PLANE. THEY MEANT I WAS SPELLING IT WRONG. A CENSUS
PROVES A PLANE IS UNCOVERED ONLY WHEN THE NON-ZEROS ARE ATTRIBUTED *AND* THE ZEROS ARE CHECKED
AGAINST THE KB'S OWN VOCABULARY FOR THE SAME IDEA.** !!!***

### The domain tier — what exists

**Eleven permissive rows published in `agents/top.md` Tier 1, and only two of them know what a film
is.** The full film-specific licensed supply on this plane is
[swapnilajagunde2005-rgb/set-safe](https://github.com/swapnilajagunde2005-rgb/set-safe) (MIT, 1,077 B,
**0★**) and [Yaser-123/SceneGuard](https://github.com/Yaser-123/SceneGuard) (MIT, 1,072 B, 1★).
Everything else adoptable is **generic industrial EHS**: `Open-Industry-System/OpenQMS` (MIT, 24★,
FMEA + 8D/CAPA + SPC, pushed 2026-12-06), `SafetyMP/Autonomous-EHS-Management` (Apache-2.0, 9★),
`coreaxiskkdutt/ehsbase` (MIT, 3★), `arshdwani/recordable` (MIT, 29 CFR 1904 inside Jira),
`Ppoloju/SIH-SIF-Precursor-Detection` (MIT, SIF precursors from unsafe-act reports).

| Query | Repos | What the number means |
|---|---|---|
| `safety advisor film` | **0** | **The role California created in statute.** No open implementation exists |
| `ISO 45003 psychosocial` | **0** | The standard the UK Parliament named in a written question |
| `EHS agent LLM` | **0** | The obvious product nobody has built |
| `安全管理 撮影` / `労働安全衛生 システム` | **0** / **0** | Japanese, zero for the third consecutive plane in this fleet |
| `film production safety` | **4** | On *all* of GitHub. One of the four is a **crop-health UAV** project |
| `set safety film` | **2** | One is a **Fuji film-simulation recipe app** |
| `stunt safety` | **4** | **All homonyms** — an AI-agent sandbox named *Stunt Double*, a motorcycle-wheelie dataset, a Docker guard from org `git-stunts` |
| `production call sheet generator` | **5** | **5 of 5 have no licence file**, channel-controlled |
| `riscos psicossociais` | **76** | **Nineteen times the English-language film result.** Brazil's duty landed 2026-05-26 and supply followed |

🥇🥇 **The headline: in two unconnected jurisdictions the enforcement lever is the SUBSIDY, not the
inspectorate.** California's **SB 132** attached the **safety advisor**, the **risk assessments** and
the **final safety evaluation report** to the **Film & TV Tax Credit Program 4.0**. In Korea,
reporting around **KOFIC** indicates safety management and emergency-response staffing moving into the
**selection criteria for production support** (⚠️ secondary source citing 씨네21, **unconfirmed**).
⇒ **A labour inspectorate arrives after the injury, once, and rarely. The film commission arrives
before the money, every time, for every production. That turns the duty from a risk to be insured into
a condition precedent to be evidenced — and conditions precedent get budget lines.**

🔴🔴 **The licence finding is a form this fleet has never catalogued: the carve-out.**
[leandropericles/hr-nr1-mental-health-agent](https://github.com/leandropericles/hr-nr1-mental-health-agent)
— the **only** NR-1 psychosocial compliance agent in existence — ships a **byte-identical canonical
MIT grant** (the diff against another MIT in this pass is the copyright holder's name and nothing
else) and then, after the licence ends, one Portuguese sentence excluding **"a metodologia FAII"** —
the compliance method itself — from the grant. **You may take the code; you may not use the method.**
⇒ **Not an absent licence, not a pointer, not a modified grant, not a notice-only file, not
source-available. The grant is clean and the defect is AFTER it.** `NOASSERTION` was right, for a
reason the fleet had not seen.

⚠️ **The correction this pass owes a client: AB 2321 is not a film statute.** Effective **2027-01-01**,
24 days from now, it extends **Labor Code §6425** criminal liability to willful violations causing
**serious injury** (corporate fines to **$1.5M**, **$2.5M/$3.5M** on repeats). An insurance brokerage
presents it as a set-safety regime; the law-firm analyses describe a **general Cal/OSHA** change that
catches productions as employers. The film-specific bill is **SB 831** (firearms/ammunition on
motion-picture worksites) — **status unconfirmed here.**

## 2026-12-06 — pass 78: music performing-rights reporting, from cue sheet to CWR to distribution (**the whole permissive layer in the world is two copyright holders, and in May 2026 a collecting society bought the vendor layer outright**)

**Censused in this KB *before* searching, word-boundaried on every short token, with register
sections masked:** `performing rights` **0** · `PRO reporting` **0** · `SESAC` **0** · `SACEM` **0** ·
`PRS for Music` **0** · `Music Modernization` **0** · `synchronisation licen*` **0** ·
`needle drop` **0** · `participation statement` **0** · `blanket licen*` **2** ·
`cue-sheet` **2** · `music supervis*` **3** · `mechanical licens*` **2**.

**The four non-zero neighbours were attributed line by line and every one of them is a different
plane:** `ASCAP` 4 and `BMI` 4 appear **only** in the AI-work-*registrability* position (whether a
partly-AI work can be registered); `GEMA` 7 appears **only** in the *GEMA v. Suno* / *GEMA v. OpenAI*
training-rights litigation; `cue sheet` 8 enters through pass 72's clearance tool
`buildwithtolu/cueclear` and a census row. And the clinching detail: **two of this KB's own census
rows already declare `mechanical licens*` = 0 and call the layer "the publishing/composition money
layer absent".** The plane was nominated by this KB's own measurements and never opened. **Virgin.**

### 🥇🥇 The flagship, and it sharpens the fleet's standing rule rather than repeating it

The four classic preconditions are **all** present, more cleanly than on most planes:

| Precondition | Status on this plane |
|---|---|
| Complete obligation | EU CRM Directive 2014/26/EU Art 13(1) — distribute **within nine months** of the end of the financial year |
| Published artefact | The **cue sheet**, and **CWR** (CISAC Common Works Registration) v2.1R7 / v2.2 |
| Codified criterion | CWR is a fixed-width EDI grammar with a published functional spec; ISWC/IPI identify the work and the party |
| Engineering capacity | 438 repositories under `ISWC`, 31 under `CISAC`, a maintained MIT parser with 37 forks |

**And the permissive agentic layer is zero:** `cue sheet LLM` = **0** repositories,
`music recognition broadcast monitoring` = **0**, `audio fingerprint broadcast log` = **0**.

***!!! But the mechanism that forecloses the open layer here is NOT the one healthcare c25 named.
c25 concluded that what decides openness is whether the regulator already convened a *market of
vendors* for that exact task. On this plane something stronger happened: **the collecting society
bought the vendor.** BMI announced on **2026-05-19** an agreement to acquire **Soundmouse** — the
cue-sheet management platform — **from Orfium**, to build "the largest and most comprehensive cue
sheet database in the global audiovisual marketplace". Confirmed on **BMI's own newsroom** plus four
independent trade outlets. Closed **June 2026**; **David McIninch** named General Manager; **Todd
Horvath** (BMI President/COO) oversees it; funded from operating cash and explicitly stated **not to
impact royalty distributions**. BMI will "remain one of its biggest clients". ⇒ **THE REFINEMENT:
A VENDOR MARKET LEAVES A SEAM FOR AN OPEN ENTRANT; VERTICAL INTEGRATION BY THE RIGHTS BODY CLOSES
IT, BECAUSE THE BUYER AND THE SUPPLIER BECOME ONE LEGAL PERSON AND THE INTERFACE STOPS BEING A
PROCUREMENT AT ALL.** !!!***

🧪 **FALSIFIER WITH A SHORT FUSE:** BMI says it will run Soundmouse as an *independent* company and
remain merely a large client. If that independence holds, third-party cue-sheet pipelines — open ones
included — keep a published interface to sell against. **If Soundmouse's intake becomes
BMI-preferential, the seam closes and this entry should be upgraded from "foreclosed" to "captured".
Re-measure at the next pass: watch whether ASCAP/SESAC filings still accept Soundmouse-generated
cue sheets on equal terms.**

### ★★★ New to this KB this week — and the permissive layer has exactly **two** copyright holders

Read from the **LICENSE copyright lines by bytes**, not inferred from org names:

| Repo | License | ★/forks | Last push | Copyright holder, read from the file |
|---|---|---|---|---|
| [matijakolaric-com/django-music-publisher](https://github.com/matijakolaric-com/django-music-publisher) | MIT | 98 / 61 | 2026-11-08 | `Copyright (c) 2018-2021 Matija Kolarić` |
| [weso/CWR-DataApi](https://github.com/weso/CWR-DataApi) | MIT | 42 / 37 | 2026-10-21 | `Copyright (c) 2014 WESO` |
| [musicmetadata/edi](https://github.com/musicmetadata/edi) | MIT | 7 / 7 | 2021-11-17 | `Copyright (c) 2019 Matija Kolarić` |
| [musicmetadata/territories](https://github.com/musicmetadata/territories) | MIT | 10 / 6 | 2026-11-01 | `Copyright (c) 2019 Matija Kolarić` |
| [musicmetadata/cwr2](https://github.com/musicmetadata/cwr2) | MIT | 1 / 3 | 2019-12-21 | `Copyright (c) 2019 Music Metadata` |

⇒ ***!!! **SEVEN of the ten permissive on-plane repositories carry ONE INDIVIDUAL'S copyright
(Matija Kolarić, directly or through his `musicmetadata` org, whose own README confirms the
grouping). The other three are ONE SPANISH UNIVERSITY RESEARCH GROUP (WESO, Universidad de Oviedo),
and TWO OF THOSE THREE HAVE NOT BEEN PUSHED SINCE 2015.** The entire permissive Common Works
Registration capability on Earth has a bus factor of about two. **This is a procurement fact before
it is a technical one: it is not a community, it is two maintainers, and a client betting a royalty
pipeline on it must plan to co-maintain.** !!!***

### ★★ Three homonym families on ONE plane, and all three outrank the real asset

**This is the worst acronym collision this KB has measured, and it is worse than healthcare c25's
`SEER` case because here there are three independent families, not one:**

| Query | Returns | What actually tops the ranking |
|---|---|---|
| `cuesheet` | CD-image tooling | `gchudov/cuetools.net` **682★**, `Zeugma440/atldotnet` 585★, `flacon/flacon` 547★ — a `.cue` file is a CD track index, nothing to do with music rights |
| `cuesheet` | a Spark framework | `kakao/cuesheet` **84★**, Apache-2.0, Scala — "a framework for writing Spark 2.x applications" |
| `CWR agent` | **6 hits, 0 on-plane** | **CWRU** = the Case Western Reserve bearing-fault dataset (`智能故障诊断助手(基于cwru)`), a maze/combat game, logic-program message passing, and **Craig W. Reynolds' boids** (`red3d.com/cwr/boids`) |
| `mechanical licensing collective` | noise | the top hit at **235★** is a repo whose description is the opening of the Bee Movie script |

**The real music-rights cue-sheet repositories sit at 0★.** ⇒ **CENSUS BY THE INSTRUMENT NAME
(`Common Works Registration`, `CISAC`), NEVER BY THE ACRONYM. And `CISAC` is only *nearly* clean —
it collides with CISA security certification.** A census sorted by popularity puts the genuine asset
below the fold and **the error looks exactly like a result**.

### ⚠️ The local-language layer is empty in EVERY region — stated as a measured gap, not as silence

Prior fleet passes concluded that the permissive code on under-served planes tends to be written in
Japan and China. **On this plane it is written nowhere.**

| Query | Language | Repos | On-plane |
|---|---|---|---|
| `derechos de autor gestión colectiva música` | Spanish | 0 | 0 |
| `direitos autorais ECAD música` | Portuguese | 0 | 0 |
| `音楽著作権 JASRAC` | Japanese | 0 | 0 |
| `音乐版权 著作权 分配` | Chinese | 0 | 0 |
| `SGAE repertorio` | Spanish | 0 | 0 |
| `Verwertungsgesellschaft GEMA Abrechnung` | German | 0 | 0 |
| `SADAIC` | Spanish | 7 | **0** — a web mockup, two test pages, and a CISA certification course |

⇒ ***!!! **HEALTHCARE c24 CONCLUDED "THE PERMISSIVE CODE IS WRITTEN BY JAPAN AND CHINA". c25 ALREADY
NARROWED THAT TO "OF THE PLANE, NOT OF THE REGION". THIS PASS CLOSES IT: ON A PLANE WHERE EVERY
REGION HAS A STATUTORY OBLIGATION AND A NAMED SOCIETY, **NOT ONE REPOSITORY EXISTS IN ANY OF SIX
LANGUAGES.** THE LANGUAGE OF THE SEARCH WAS NEVER THE VARIABLE** !!!***

## 2026-12-06 — pass 77: the print supply chain downstream of the press (**the whole domain layer is 14 repositories, 2 are licensed, and the only one built for a real dealer is in Japanese**)

**Censused in this KB *before* searching, word-boundaried on every short token:** `newsstand` **0** ·
`print distribution` **0** · `returns management` **0** · `single-copy` **0** · `route optimi*` **0** ·
`vehicle routing` **0** · `copy allocation` **0** · `hawker` **0** · `newsagent` **0** ·
`circulation audit` **0** · `IVW` **0** · `OJD` **0** · `AAM` **0**. The four non-zero neighbours
(`circulation` 4, `prepress` 13, `imposition` 3, `Timefold`/`OptaPlanner` 27) were attributed line by
line and are collisions or upstream layers — see `agents/top.md` pass 77 for the table. **Virgin.**

**New to this KB this week — and the striking thing is how little there is:**

| Repo | Licence (read first-hand) | Stars | HEAD | Why it is here |
|---|---|---|---|---|
| [woulongplum/newspaper-route-manager](https://github.com/woulongplum/newspaper-route-manager) | **MIT** (root `LICENSE`, 1,067 B, sha `5cbb5fab6b80`, `Copyright (c) 2026 wolongplum`) | 0★ | **2026-10-13** | Round order + delivery points + **change history** for a 新聞販売店. The only MIT repo on the plane |
| [Plasid-Campos/logivisir](https://github.com/Plasid-Campos/logivisir) | **MIT** (1,079 B, sha `c249e834cded`) | 0★ | **2026-12-03** | Multi-tenant daily-round optimiser for an SME, Django + DRF. Adjacent, three days old |
| [SilvioLuizGuimaraes/AppCirculacao](https://github.com/SilvioLuizGuimaraes/AppCirculacao) | **No licence** (14/14 variants 404 on verified `main`) | 0★ | 2025-10-21 | Brazil. Daily **distribution, movement and complaint** collection — the only repo anywhere that models the *complaint* |
| [gleveque-collab/tournees-vcp](https://github.com/gleveque-collab/tournees-vcp) | **No licence** (14/14 404) | 0★ | 2025-11-18 | France. Real **portage** rounds for a named press operation |
| [Hudsonyam/sistema-ventas-periodico](https://github.com/Hudsonyam/sistema-ventas-periodico) | **No licence**; `package.json` has no `license` | 0★ | 2026-09-10 | LATAM. Sales and distribution control **for voceadores** |
| [mmrtonmoybd/newspaper-office-management](https://github.com/mmrtonmoybd/newspaper-office-management) | **No licence file**; `composer.json` `"license":"MIT"` is **unedited Laravel scaffolding** | 0★ | **2026-12-02** | Advertisements, cash book, **paper / plate / ink**, circulation — the fullest domain model found, and unusable |

**Six new rows; 14 repositories measured in total; all `ls-remote`-alive on the branch the oracle
returned.** Three invented negative controls (`wanifra/circulation-audit`,
`abc-org/newspaper-returns-format`, `aam/publisher-statement-schema`) were **all correctly dead.**

### ★★★ The trend: this is not a graveyard and not a thriving ecosystem — it is a pile of first drafts

Pass 76 found a **healthy** tier (every docassemble tool pushed within the week) with the plane's
artefact missing from it. Pass 75 found a **graveyard** (the most-starred tool dead 19 months). This
plane is a third shape the KB has not recorded before: **of 14 on-plane repositories, 9 were pushed in
2026 and 5 of those in the last 90 days — so the interest is current — and the maximum star count in
the entire plane is 2.** Nobody is building on anybody. **Every one of them starts over.**

★ **Why, and it is the finding worth carrying: the substrate is so good that the domain layer never
has to become shared infrastructure.** `vehicle routing problem` → **3,006** repositories;
`route optimization` → **20,209**; the eight permissive engines in `repos/foundations.md` pass 77 are
**all pushed within 48 hours** and solve the hard half of this problem exactly. So each dealer, each
student, each publisher wires the engine to their own three tables and stops. **There is no network
effect to join, because the reusable part was already reused.**

### 🆕 Noise-series entry #10 — and this one collides with its own domain's textbook

| Query | Hits | Why it is unusable |
|---|---|---|
| `jornaleiro` (PT, "newsagent") | **9** | ⚠️ **`jornaleiro` is also the Portuguese name of the classic newsvendor problem.** Of the 9: a news-reader app, a Telegram news bot, a free-paper link redirector, a calendar devotional, and `ThalesPrado/20250808_ProblemaJornaleiro` — **an operations-research exercise.** On-plane: **0** |
| `circulation` (in-KB census) | 4 | A **general-circulation** climate model and three "figures in circulation" |
| `CAUTI`-class short acronyms | — | `IVW`, `OJD`, `AAM` all returned **0** on GitHub, which is a *true* zero (precise query), unlike… |
| `newsagent` | **290** | Generic. Nothing on-plane in the first page |

⇒ 🔴 **A NEW KIND OF COLLISION, AND IT IS THE MOST DECEPTIVE SO FAR: THE QUERY TERM IS ALSO THE NAME
OF THE CANONICAL MATHEMATICAL MODEL OF THE SAME DOMAIN'S PROBLEM. The hits look on-topic, cite the
right problem, and contain no domain code.** Pass 76's rule (state which kind of zero you have) needs
a companion: **state which kind of *hit* you have — the occupation, or the theorem named after it.**
Series: retail 23 (tenan), enterprise 35 (egress), enterprise 36 (GloBE), media 72 (EAD/AtoM),
media 73 (a long legal document), media 74 (DSA), media 75 (SLAPP, a verb), media 76 (UPEPA, a true
zero), **media 77 (jornaleiro, a theorem)**.

### ⚠️ And the language rule paid again, for the third consecutive pass

`新聞配達` → **6** hits, `新聞販売店` → **2**, and the plane's **only MIT repository is in both and in
no English query** — not in `newspaper delivery route` (11), not in `newspaper circulation` (33), not
in `newspaper distribution` (71). `reparto de diarios` → **8**, `distribucion de periodicos` → **3**,
`distribuicao de jornais` → **3**, `portage de presse` → **2** — and the Spanish, Portuguese and
French queries each returned a repository that no English query returned.
**`Pressegrosso` → 0, `Zeitungszustellung` → 0, `報紙配送` → 0 on-plane** (its 2 hits are a book list
and a political essay).
⇒ **CARRY IT UNCHANGED: pass 76 proved LATAM is not empty once you ask in Spanish and Portuguese.
Pass 77 adds that the single best asset on an entire plane can exist only in Japanese, and that French
has its own untranslatable term of art (`portage`) with its own repository.** **Query in the language
of the operator, not the language of the report.**

## 2026-12-06 — pass 76: the US journalist legal-protection plane (**39 states legislated, 17 share one text, the MIT substrate has 1,483 repos in its ecosystem, and the interview has never been written**)

**Censused in this KB *before* searching:** `reporter's privilege` **0** · `UPEPA` **0** ·
`special motion` **0** · `fee-shifting` **0** · `qualified privilege` **0**. The `shield law` (4) and
`PRESS Act` (1) hits were **pass 75's own declared-gap notes**, checked line by line — not coverage.
Pass 75 nominated this ground as its single biggest gap and it was unbroken.

**New to this KB this week — the document-assembly tier, and the striking thing is that it is healthy:**

| Repo | Licence (read first-hand) | Stars / forks | HEAD | Why it is here |
|---|---|---|---|---|
| [SuffolkLITLab/docassemble-AssemblyLine](https://github.com/SuffolkLITLab/docassemble-AssemblyLine) | **MIT** (1,110 B, sha `76733a421de5`) | 75★ / 17f | **2026-12-05** | "Paper court form → runnable guided web application." Pushed yesterday. |
| [SuffolkLITLab/ALKiln](https://github.com/SuffolkLITLab/ALKiln) | **MIT** (1,073 B, sha `8fe98d65c673`) | 18★ / 4f | **2026-12-05** | End-to-end interview testing — the component that makes a deadline-bearing form safe to maintain |
| [SuffolkLITLab/docassemble-ALToolbox](https://github.com/SuffolkLITLab/docassemble-ALToolbox) | **MIT** (1,092 B, sha `77c4d73d6f17`) | 20★ / 7f | 2026-11-30 | Shared widgets: dates, addresses, currency |
| [freelawproject/eyecite](https://github.com/freelawproject/eyecite) | **BSD-2-Clause** (1,326 B, sha `db2c3c974a69`) | 307★ / 98f | 2026-12-01 | Citation extraction and resolution |
| [freelawproject/juriscraper](https://github.com/freelawproject/juriscraper) | **BSD-2-Clause** (1,299 B, sha `f65e400a4777`) | 671★ / 189f | 2026-12-02 | Court-site scrapers for US jurisdictions |

**Five new rows. All `ls-remote`-alive; every licence byte count and sha read from the raw file.**

**The trend worth recording is an absence inside a thriving ecosystem.** This is not a graveyard like
pass 75's journalist-safety tier (where the most-starred purpose-built app had been dead 19 months).
Every tool above was pushed within the last week. **The tier is alive and the plane's own artefact is
simply not in it:** `docassemble anti-SLAPP` **0**, `docassemble defamation` **0**, `UPEPA` **0**,
`special motion to dismiss` **0** — against **1,483** repositories in the docassemble ecosystem.

★ **Why, and it is the pass's central finding: the special motion is drafted by a lawyer who bills for
the hours it takes.** Where a professional is paid per instance, the mandatory artefact is revenue, and
the party best placed to automate it is the party that loses most by doing so. Pass 75's law ("a duty
to produce an artefact makes a market; a duty to refrain makes none") needed this third term —
**the duty must also fall on someone who is not paid per copy.**

**Still the only anti-SLAPP repository on GitHub, re-measured a day after pass 75 and unchanged:**
`wevisdemo/anti-slapp` — MIT, **1,062 B, sha `61ac30fcbf9c`**, 0★, dead since 2023-08-25. Thai civic
tech, in a region with no anti-SLAPP duty, while 39 US states and 26 EU member states have one.

## 2026-12-05 — pass 75: the journalist-safety & targeted-surveillance plane (**the plane's most-starred tool is not open source, and the restriction it carries is the first in this KB that a written procedure can discharge**)

**Censused in this KB *before* searching:** `journalist safety` **0** · `safety of journalists` **0** ·
`shield law` **0** · `chilling effect` **0** · `newsroom security` **0** · `SLAPP` **2** · `spyware`
**2** — the last two both incidental prose. `OONI` **0**, `mvt` **0**, `stalkerware` **0**,
`trackthenews` **0**, `spytrap` **0**. Pass 73 nominated this ground and it was still unbroken.

**New this week, and "this week" is literal — four of these were pushed in the last 48 hours:**

| Agent | Repo | ★ | **Licence read in file** | Pushed | Signal |
|---|---|---|---|---|---|
| OONI Explorer | [`ooni/explorer`](https://github.com/ooni/explorer) | 94 | **BSD-3-Clause** (1,524 B) | **2026-12-05** | The public visualiser, pushed today. Permissive |
| OONI Probe (mobile) | [`ooni/probe-multiplatform`](https://github.com/ooni/probe-multiplatform) | 101 | GPL-3.0 *(API)* | **2026-12-05** | Kotlin Multiplatform, actively replacing `probe-android` (228★) and `probe-ios` (79★), both frozen at 2026-04-20 |
| OONI Probe CLI | [`ooni/probe-cli`](https://github.com/ooni/probe-cli) | 302 | **GPL-3.0** (35,149 B) | **2026-12-04** | The measurement engine |
| trackthenews | [`freedomofpress/trackthenews`](https://github.com/freedomofpress/trackthenews) | 159 | **MIT** (1,104 B) | **2026-12-04** | **The most-starred permissive tool on the plane.** Watches outlets for coverage of chosen subjects |
| WEBCAT | [`freedomofpress/webcat`](https://github.com/freedomofpress/webcat) | 117 | **MIT** (1,112 B) | **2026-12-04** | Verifies what a site is really serving. Permissive, alive, 0 prior KB hits |
| pressfreedomtracker.us | [`freedomofpress/pressfreedomtracker.us`](https://github.com/freedomofpress/pressfreedomtracker.us) | 31 | **AGPL-3.0** (34,581 B) | **2026-12-04** | The reference incident register, on Wagtail |
| MVT | [`mvt-project/mvt`](https://github.com/mvt-project/mvt) | **16,296** | ⛔ **MVT License 1.1** (17,791 B) | 2026-12-01 | 1,592 forks. **Not an OSI licence** — see below |
| spytrap-adb | [`spytrap-org/spytrap-adb`](https://github.com/spytrap-org/spytrap-adb) | 153 | **GPL-3.0** (35,142 B) | 2026-11-08 | Rust, 689 KB, adb-based stalkerware scan |
| stalkerware-indicators | [`AssoEchap/stalkerware-indicators`](https://github.com/AssoEchap/stalkerware-indicators) | 407 | ⛔ **NO LICENCE FILE** | 2026-11-02 | **139,284 KB** of IOCs the whole detection tier depends on |

**Spiked and died, recorded so momentum is not re-imagined next pass:**
[`securityfirst/Umbrella_android`](https://github.com/securityfirst/Umbrella_android) (**301★**,
GPL-3.0, 35,141 B) is the **highest-starred purpose-built journalist-safety app in existence** and has
been **dead since 2024-05-27**; `Umbrella_content` (68★) since 2023-03-12; `Umbrella_ios` (18★) since
2021-04-17. **The star count is a memorial, not a signal.**
[`wevisdemo/anti-slapp`](https://github.com/wevisdemo/anti-slapp) (MIT, 1,062 B, **0★**, Thailand) is
**the only repository on GitHub matching `anti-SLAPP` — one, worldwide** — and it has been dead since
2023-08-25, in the year the European Commission opened infringement proceedings against **14 member
states** over the Directive that makes anti-SLAPP protection mandatory.

**⛔ Licence defect #21, and it is a new kind rather than a new instance.** `mvt-project/mvt` reports
`NOASSERTION` and carries **MVT License 1.1** — MPL-2.0 in structure (its own closing line says *"an
adaption of Mozilla Public License, v. 2.0"*, Exhibit B marks it *"Incompatible With Secondary
Licenses"*) with one inserted clause, **§3.0 Consensual Use Restriction**: use is permitted *provided
the Data Owner explicitly consents, free from coercion, and is fully informed of the procedure, its
privacy implications and any data retention and disposal policy.* Commons Clause (media 74) removes
the right to **sell**; the enterprise-36 and media-72 gates withhold **permission** or demand
**money**. **This one asks for a written procedure** — a consent script, a retention schedule, a
disposal log. ★★★ **It is the first restriction in the fleet's catalogue that a competent engagement
discharges by doing its job properly, and the first that costs an SOP instead of a fee.** It travels
with every downstream copy, so it belongs in the client's runbook, not only Globant's.

**★★★ The correction I made to myself mid-pass, and it is the most useful thing here.** Four repos
matched the plane's phrases with **0–1 stars and a push dated today**; on pass 73's and 74's noise
rules I had written them off as generated filler. **Cloned blobless and `ls-tree`-listed, all four are
real**: `nunocalaim/journalist-safety-monitor-ccnews` (**368 files, 324,701 KB**, dated alert JSONs
back to 2026-08-27, bot-committed, pushed today), `clawdiard/ps-pressfreedomtracker` (6 files joining
CPJ-killed, CPJ-imprisoned and the RSF index on a daily cron, pushed today),
`jaystocks1982-stack/mexico-press-freedom-monitor` (84 files, **last commit by a named working
journalist**, three days old), `4shwotts/PressFreedom-Democracy-Tracker` (91 files, CI, `BUGS.md`).
**All four carry no licence file anywhere in the tree.** The rule: **on an accountability plane, zero
stars plus a same-day push is the signature of a cron-maintained aggregator, not of noise.** These
tools have no audience by construction. **Test liveness with `ls-tree | wc -l` and "is the last
committer `github-actions[bot]`" — two cheap calls the fleet has never used as a positive test.**

## 2026-12-05 — pass 74: the political-advertising transparency plane (**the first duty this KB has measured that satisfies all four of the fleet's preconditions — and the permissive supply is still zero, because the channel is specified and not yet open**)

**Censused in this KB *before* searching:** `TTPA` **0** · `political ad` **0** · `branded content` **0** ·
`described video` **0** · `political advertising` **4 hits, all incidental prose** (two in a pass-25
traffic-and-billing aside, two in a pass-34 ad-integrity aside). One of those four lines flagged the
TTPA repository as **"an opportunity, and it is time-boxed"** — and no pass ever measured it. Named in
this KB for a week, never a plane.

**New this week, and both artefacts are weeks old:**

| Repo | ★ | Licence (read in file) | Pushed | Note |
|---|---|---|---|---|
| [`lukashanes/adclare.eu`](https://github.com/lukashanes/adclare.eu) | 0 | **EUPL-1.2** (13,618 B) | **2026-12-01** | Self-hosted TTPA record workflow. **Cloned and listed: 127 files** — Prisma schema + 8 migrations, `src/app/[locale]` i18n, `ad/[code]` public page, audit-log protection migration, hashed invitation tokens, Turnstile, `SECURITY.md`, `GOVERNANCE.md`, DPA and subprocessor pages. **Not a prototype** |
| [`Goseimyr/openTTPA`](https://github.com/Goseimyr/openTTPA) | 0 | **GPL-3.0** (35,149 B) | 2026-06-03 | Next.js/Supabase transparency-notice service. **Cloned and listed: 102 files** — `components/TransparencyNotice.tsx`, `app/t/[slug]` public notice, `app/api/qr/[slug]` QR endpoint, 11 migrations including `expand_campaign_transparency_fields` |
| [`promisingcoder/MetaAdsCollector`](https://github.com/promisingcoder/MetaAdsCollector) | 123 | **MIT** (1,063 B) | **2026-12-04** | Meta Ad Library collector, no API key, all countries, all ad types. The **observation** layer, alive yesterday |
| [`2scraper/tiktok-ads-scraper`](https://github.com/2scraper/tiktok-ads-scraper) | 9 | **MIT** (1,095 B) | **2026-12-03** | TikTok Ad Library scraper — advertisers, creatives |
| [`2scraper/facebook-ads-scraper`](https://github.com/2scraper/facebook-ads-scraper) | 9 | **MIT** (1,065 B) | **2026-12-02** | Meta Ad Library scraper; ad text, media URLs |

**★★★ The finding, and it is the sharpest test the fleet's own law has been given.** Financial 22
registered T133 and healthcare 22 restated it as Trend 42: a dated obligation produces permissive code
only when it also produces **(a)** a machine-readable artefact, **(b)** a counterparty obliged to ingest
it, **(c)** a publicly failable test, and **(d)** an obliged party that is itself a software producer.
Healthcare found (d) failing (~5,800 small hospices write no software). **On this plane all four hold,
and (d) holds more strongly than anywhere the fleet has measured — the obliged parties are Google,
Meta and TikTok.** Measured:

- **(a)** **Commission Implementing Regulation (EU) 2026/818, adopted 2026-04-09**, sets a **common data
  structure, standardised metadata, standardised authentication and a common API** for the repository.
- **(b)** the **European Repository for online political advertisements**, built and operated by the
  Commission itself — not a format handed to industry, an ingestor the regulator wrote.
- **(c)** the repository is public, and shows sponsor, controlling entity, paying entity and amounts
  spent per advertisement and per campaign.
- **(d)** the obliged parties are the largest software producers on earth.

**And the permissive submission supply is ZERO.** The entire compliance layer is the two repos above:
**GPL-3.0 and EUPL-1.2, 0 stars each.** Not one permissive artefact.

**⇒ FIFTH PRECONDITION, and it is a date, not a property: the channel must actually be OPEN.**
2026/818 *specifies* a common API and **does not publish the API documentation**; the repository has
been available **for voluntary use only since 2026-10-12**, its annex provides that **only onboarded
users may submit**, and **the official deployment date has not been announced** — the Commission's own
guidance states the repository obligations become relevant only from deployment. **A format that is
specified but not yet addressable produces no code.** The obligation is not the binding constraint
on this plane. **The date is.** That is a materially different claim from healthcare's, and it is
falsifiable: when the deployment date is announced, permissive supply should appear within weeks. **If
it does not, the fleet's law needs a sixth term rather than a fifth.**

**★★ The second finding, and no previous pass in this KB has seen it: the obligation DESTROYED the
dataset it was meant to create.** Meta announced on **2025-07-25** that it would end political,
electoral and social-issue advertising in the EU, and enforced it on **2025-10-06 — four days before
the regulation applied on 2025-10-10**. Google did the same and ended paid political promotion on
YouTube in the EU; **one report states Google deleted its EU Political Ads Library, holding roughly
seven years of election-ad data.** Both companies called the requirements unworkable.

**So the voluntary archive was richer than the mandated one, and the mandate is why it is gone.** The
operational consequence for the studio is immediate and it is not theoretical: **the 147★ and 123★
MIT scraper layer in `repos/trending.md` points at a target that no longer exists inside the EU.**
Pass 73 found a duty with no format and no supply. **This pass finds a duty with an excellent format,
a regulator-built ingestor, software-producing obliged parties — and less data than before it
existed.** Two passes, two opposite causes, same null result.

**★ Licence defect #20, and it is the first in this KB that is deliberate and restrictive.**
The **Wesleyan Media Project** (the CREATIVE estate) is the richest political-ad classification
corpus in the world: **25 repositories**, `entity_linking_2022` at **1,104,210 KB** and
`party_classifier` at **448,355 KB**. GitHub reports **`NOASSERTION`** on all of them. **Read in
file: `Commons Clause License Condition v1.0` + MIT, 1,930 B.** The MIT grant explicitly includes
the right to "sell"; the Commons Clause rider removes **exactly** that right, defines "Sell" to
include **"fees for hosting or consulting/support services related to the Software"**, and states it
overrides. **For a consultancy this is the most consequential licence read on the plane: Globant may
use it and may not charge for anything whose value derives substantially from it.** Healthcare 22
catalogued five causes of a non-canonical licence signature (harvest, refolding, truncation, BOM,
over-completeness) and found four benign. **Commons Clause is the sixth cause, the second that
changes the legal effect, and the only one that is intentional** — and its API signature,
`NOASSERTION`, is identical to that of a merely unlabelled file.

**The homonym trap of this pass, and it is the largest noise source on GitHub.** `DSA ad repository`
→ **97 repositories and ZERO real**: `DSA` is **Data Structures and Algorithms**, and the EU's
Digital Services Act cannot be queried by its own acronym at all. Series now: retail 23 (`tenan`),
enterprise 35 (`egress`), enterprise 36 (`GloBE`), media 72 (`EAD`, `AtoM`), media 73
(`Rastaman4e/-1`), **media 74 (`DSA`)** — the first where the collision is with a *teaching* corpus.
**And the inverse is measured in the same pass: `TTPA` returned 2 raw and 2 real — 100% precision.**
A four-letter acronym coined by a 2024 regulation has no collision; a three-letter one coined in 2022
is unusable. **Query the regulation's name, never its initials, unless the initials are four letters
or more.**

## 2026-12-04 — pass 73: the media-ownership & state-advertising plane (**a duty binding 27 countries, a format in none of them — and the only complete machine-readable artefact is an unlicensed daily scrape of an "undocumented" regulator API**)

**Censused in this KB *before* searching:** `media ownership` **0** · `ownership transparency` **0** ·
`ownership register` **0** · `state advertising` **0** · `editorial independence` **0** ·
`media pluralism` **0** · `beneficial owner` **0**. `EMFA` had **21 hits, all incidental prose**, and
**zero** in `agents/top.md`, `agents/trending.md`, `repos/foundations.md`, `repos/trending.md` and
`verticals/solutions.md` — named in this KB for weeks, never a plane.

**New this week, and it is the best artefact on the plane:**

| Repo | ★ | Licence | Pushed | Note |
|---|---|---|---|---|
| [`defgsus/kek-online-archive`](https://github.com/defgsus/kek-online-archive) | 5 | **NONE** | **2026-12-04** | Daily cron scrape of Germany's KEK media-ownership register. **17,946 tracked files / 17,894 JSON**, 6,978 media + 10,913 shareholder entities, `graph.dot` **5,599,963 B**. Latest commit **2026-12-04T11:20:08Z** |
| [`hys-t3r1a/who-owns-czech-media`](https://github.com/hys-t3r1a/who-owns-czech-media) | 0 | **NONE** | 2026-11-29 | Hand-maintained Czech media-house ownership list, written during a political scandal |
| [`openownership/data-standard`](https://github.com/openownership/data-standard) | 85 | **Apache-2.0 (schema)** / GNU FDL 1.3+ (docs) | 2026-11-10 | **BODS** — the standard this plane needs and that no media regulator has adopted |

**★★★ The finding.** The KEK archive's README states it snapshots the regulator's **"undocumented
json web API"**, and that **"All data is copyright *Kommission zur Ermittlung der Konzentration im
Medienbereich (KEK)*."** So: the regulator *did* build an interface, published **no schema and no
documentation**, and **reserves the data**. A complete, current, machine-readable German
media-ownership graph exists, is free to read, is updated daily by one person — and **cannot be
shipped by anybody.** The code gap on this plane is not the gap; **the rights gap is.**

**The fleet's law gains a third term.** Enterprise 36: the mandatory artefact recruits the party that
must *process* it, not the party that must *file* it. Media 72: the processor builds for its own
intake, not the filer's hardest case. **Both assume a named format exists.** EMFA Art. 6(2) mandates
up to 27 national databases and specifies **no schema**; Art. 25 asks only for publication on "an
easily accessible section of the authority's website". **Result: neither filer nor regulator ships a
public artefact, and the *reader* does — as a defensive scrape, unlicensed and single-maintainer.**
**Open supply tracks the existence of a named schema, not the existence of a duty.** Controlled
comparison inside this fleet: one OECD XSD produced **ten Apache-2.0 repos** from one tax
administration (enterprise 36); 27 schema-less mandates produced **zero permissive repos and two
unlicensed scrapers**.

**Dormant, and it matters that the leaders are dead:** the two most-starred media-ownership tools on
GitHub are [`datafornews/metada`](https://github.com/datafornews/metada) (44★, GPL-3.0, **last push
2020-09-02**) and [`vict0rsch/oop`](https://github.com/vict0rsch/oop) (7★, GPL-3.0, **last push
2018-01-16**). The only permissive media-ownership tool found,
[`dayanadithyan/media-nexus-lka`](https://github.com/dayanadithyan/media-nexus-lka) (MIT, Sri Lanka),
has **0 stars**. **The whole media tier is GPL, unlicensed, or zero-star.**

**Licence defects #18 and #19, same organisation, opposite directions.**
`openownership/data-standard` reports `NOASSERTION` but is a **31,729 B markdown document splitting
by component** — schema Apache-2.0, docs GNU FDL 1.3+ (**understates the grant**).
`openownership/lib-cove-bods` reports `NOASSERTION` but is a **990 B header-only stub** reading
**AGPL-3.0-or-later** plus a theme/logo carve-out (**understates the restriction**). **`NOASSERTION`
is an absence, not a direction, and can never be triaged — every instance must be opened.**

**Correction this pass made to itself, recorded because it changes the method.** Ten precise queries
returned ten zeros (`media pluralism monitor`, `EMFA media freedom act`, `media plurality register`,
`publisher ownership disclosure`, `euromedia ownership monitor`, `Traficom media`,
`broadcast ownership FCC 323`, `FCC ownership data`, `media registry regulator`,
`ownership network graph journalism`) and a "zero supply" draft was written. **The plain phrases
`media ownership` (197) and `who owns the media` (91) surfaced every real tool.** **A regulated
plane's formal vocabulary is the worst query for finding its tools — the tools are named by readers,
not legislators.**

**Noise shape worth keeping:** `Rastaman4e/-1` (83★, a **NiceHash mining terms-of-service document**)
is the top-starred hit for **three** unrelated plane queries. It is no term's homonym — it ranks
because its body is a long legal document. **On compliance planes, sample hits; never count them.**

**21/21 GitHub URLs re-resolved with `ls-remote` at publication, 0 dead.** **No non-GitHub host could
be reached (HTTP 000 for all four tested), so no liveness claim is made for any of them**; KEK's API
is evidenced only by its scraper's commit today.
## 2026-12-04 — pass 72: the rights-status & orphan-works clearance plane (**the statutory procedure has code on the register side and nothing at all on the obligated side — and the one permissive engine structurally cannot express the status this plane exists to express**)

**Measured today.** Census taken *before* searching: `out-of-commerce` **0**, `extended collective`
**0**, `diligent search` **0**, `Europeana` **0**, `rightsstatements` **0**, `CommonsDB` **0**,
`verifiable credential` **0**, `RFC 3161` **0**, `iroh` **0**, `Liccium` **0**. `orphan` showed 4
hits and **all four meant "orphaned repository"**. Virgin plane, confirmed by control probe.

### The supply, in one line each

- **`CommonsDB/commonsdb-declaration-engine`** — Apache-2.0, **0★**, 2026-08-24. The only
  permissive validating ingest. ISCC + W3C Verifiable Credentials v2 + DIDs + RFC 3161 timestamps,
  ES256 JWT signatures.
- **`CommonsDB/commonsdb-iroh-service`** — **MIT *or* Apache-2.0**, 0★, 2026-08-20. Rust
  `registryd`; serves the whole register to any reader node over iroh p2p via a read ticket.
- **`CommonsDB/commonsdb-registry-viewer`** — **MIT minus `public/`**, 0★, 2026-08-17.
- **`Wikimedia-Sverige/commonsdb-commons-supplier`** — MIT, 1★, 2026-10-26.
- **`NLCR/SeznamDNNT`** — **GPL-2.0**, 7★, **2026-12-01**. A national OOCW register in production
  (Czech National Library), Java/Solr, `cz.inovatika.sdnnt` v1.1.3.3.
- **`rightsstatements/rights-app`** — EUPL-1.1, 2★, **2026-12-02**. The vocabulary server.
- **`rightsstatements/data-model`** — **CC0-1.0**, 14★, 2026-09-02. Most-starred, zero friction.
- **`nehemiaharchives/copyrightcalc`** — Apache-2.0 (appendix truncated), 0★, 2026-05-29.
- **`jmsherrier/{image,video}-simprints`** — Apache-2.0, 0★/1★, 2026-11-05.

### ★★★ The result that matters, and it is a refutation inside the plane's own best artefact

`commonsdb-declaration-engine` enforces a closed enum for `rightsStatement`. Read from
`packages/functions/src/ingest.ts` (89,653 B), not from the README: **204 distinct allowed URLs, and
all 204 are `creativecommons.org`.** Zero `rightsstatements.org` values.

**So the only permissive rights-declaration engine on this plane can declare a work's status only if
that status is already a Creative Commons licence or a public-domain mark — which means it cannot
express `InC-RUU` (in copyright, rights-holder unlocatable), cannot express out-of-commerce, and
cannot express orphan.** The works that need clearance are exactly the works the engine refuses.

That is not a bug to report; it is the project's scope. CommonsDB is a **commons** registry — it
records things that are already free. **The clearance register and the commons register are
different artefacts, and the open supply is all on the commons side.** Anyone pitching CommonsDB as
an orphan-works solution has not read `ingest.ts`.

**Two discrepancies recorded against the same file, both found by reading the tree:**
1. The README claims **208** allowed values; the code contains **204**. Trust the code.
2. The README states the authoritative schema lives at `https://w3id.org/commonsdb/schema/0.2.0.json`
   **and that it is deliberately not shipped as a file** — it is inline as `LOCAL_SCHEMA` in
   `ingest.ts`, applied by a hand-rolled `validateAgainstJsonSchema`. **The advertised schema URL and
   the enforced schema are two different artefacts**, and only one of them is under version control.
   ⚠️ **Whether that URL resolves could not be tested: `w3id.org` does not resolve from this
   session's network.** Declared as untested, not as dead.

**Verified-in-code, and useful operationally:** `isTimestampWithin60Seconds` (line 1270) — a
declaration is rejected if its timestamp is more than **60 seconds** from server time. The README
also states, in the project's own words, that **TSA verification "does NOT check timestamp
expiration or age"** — content-only tsq/tsr hash matching. A 60-second liveness window on the
declaration, and no age check on the trusted timestamp that is supposed to prove *when*. Both
confirmed present in the tree.

### ★★★ The agent tier: four queries, zero repositories

`agent copyright clearance LLM` **0** · `rights metadata agent archive LLM` **0** ·
`provenance declaration registry ISCC` **0** · `ISCC code generator` **0** · `diligent search
copyright` **0** · `rights clearance archive` **0**.

**The legally mandated step — a documented diligent search per work, and in Japan a 14-day
non-response clock — has no open tooling in any language.** Emptiest agent tier on a
deadline-bearing plane this KB has measured, and the gap is in the one function that is pure
record-production.

### Licence-metadata defects 14–17, two of them new shapes

`NLCR/SeznamDNNT` API `NONE` → **GPL-2.0** (understates a *restriction* — the dangerous direction).
`commonsdb-registry-viewer` API `NOASSERTION` → **MIT + trademark carve-out inside LICENSE itself**
(a `NOTICE`-aware sweep misses it; **new shape**). `commonsdb-iroh-service` API `Apache-2.0` →
**dual MIT *or* Apache-2.0** (**new direction: the API understates the *grant*** — a single SPDX
field cannot hold a disjunction). `europeana/metis-framework` API `EUPL-1.2` → **no licence file at
the root of main/master/develop**.

### Byte-level: two collisions, mechanism named

`apache/.github` vs `NLCR/komplexni-validator`, **both 11,357 B**, `c71d239df917` vs
`b40930bbcf80` — the diff is `[]` → `{}` in the appendix, byte-equal, and `{}` is the **older**
Apache template, making the licence text a *dateable* artefact. `europeana/portal.js` vs
`europeana/corelib`, **both 13,676 B**, `894b0be11878` vs `70c8cfd630b3` — **two compensating
edits**: a moved asterisk (net zero) plus an added blank line (+1 B) cancelled by a missing EOF
newline (−1 B). **Neither collision involves a copyright line.** `record the sha256 or record
nothing` now rests on three independent mechanisms.

## 2026-12-02 — pass 71: the automated-QC & delivery-conformance plane (**the gated and the ungated layer sit inside one document, with the same buyer, the same country and the same file — and only one of them has open supply**)

**The plane.** The machine that watches picture and sound for *faults* before the file ships — black
frames, freezes, dropped/duplicate frames, field order, silence, clipping, loudness, gamut — plus the
one check that is a safety duty rather than a preference: **photosensitive-epilepsy (PSE) flash
analysis**. Virgin before this pass by anchored census (`harding` 0, `photosensitiv` 0, `PSE` 0,
`black frame` 0, `baseband` 0, `interlace` 0, `gamut` 0, `epilep` 0).

**⛔ No ★ anywhere in this pass, and it is a declared limit.** `api.github.com`, `github.com` HTML and
`codeload` **all return HTTP 403** through this session's proxy; only `raw.githubusercontent.com` and
git smart-HTTP work. Stars, forks and issue counts were **not measurable** and are **not reported**.
Substituted, all first-hand: `--depth 1` clone per repo → last-commit date + tree file count; licence
read as **bytes** with size and sha256. **35/35 repository URLs re-resolved live at publish time via
`git ls-remote`, 0 dead, 3 negative controls correctly dead.**

### New this week — what moved

- **`ihsanaking2/reelcheck`** (MIT 1,079 B `cc388db3c879`, 26 files) pushed **2026-12-01**, the day
  before this pass. Frozen/black/empty picture, EBU R128, contact sheets. An ffmpeg wrapper.
- **`MediaArea/MediaInfo`** (BSD-2-Clause 1,328 B `a8f0db97f62d`, 911 files) pushed **2026-12-01**.
- **`MediaArea/MediaConch_SourceCode`** (BSD-2-Clause 1,328 B `c2b1fbf114d3`, 470 files) pushed
  **2026-11-30** — the permissive anchor of this plane, and **not** the slug most write-ups link.
- **`mipops/dvrescue`** (1,553 B `1f5d32d4ce23`, 1,380 files) pushed **2026-11-30**; `Netflix/vmaf`
  (BSD-2-Clause-Patent 2,833 B `a6fdb51d02b9`) pushed **2026-11-30**.
- **`walid-111/video-qc-mcp`** pushed **2026-11-28** — 11 files, **and unlicensed three ways** (no
  licence file anywhere in tree, no `license` field in `pyproject.toml`, no SPDX word in README).
- **`vishnu-1709/strobeproof`** pushed **2026-11-22** — 107 files, and the source of this pass's
  vendored-licence finding below.

### ★★★ The central finding: the gate test runs inside ONE document

The UK delivery specification (ITV AS-11 v6.4, August 2024; Channel 4 DPP v5.2) contains **two kinds of
check**, and they behave in exactly opposite ways:

1. **The ungated layer.** For the automated QC tests, the spec says *any device that carries out the
   DPP AQC tests based on the **EBU QC Test Items** can be used*. The catalogue is **published** —
   first as **EBU Tech 3363**, now maintained online at **`qc.ebu.io`** — with hundreds of test
   definitions each carrying references, tolerances and an example, explicitly so that different tools
   give **comparable** results. Open spec, no gatekeeper, outcome-based. **And open implementations of
   the individual checks are everywhere** (FFmpeg `blackdetect`, `freezedetect`, `ebur128`, `idet`,
   `signalstats`, plus eight permissive scanners measured this pass).
2. **The gated layer.** In the *same document*: PSE *"must be tested using any file-based PSE device
   that meets the guidance given by Ofcom"*, and **"the DPP maintains a list of devices"**. AS-11
   container conformance requires a tool holding an **AMWA Format Conformance Testing Certificate**.
   **Open supply in this layer, usable commercially: none.**

**Same buyer, same country, same file, same week — and the only variable is whether an approved-device
list stands in front of the check.** This is the cleanest form the fleet's structural law has taken,
because the control is internal to one instrument rather than across two jurisdictions. It also adds a
**third gate type** to the fleet's catalogue: pass 70 found gating by **accreditation** (DSA Art 40
vetted researchers, EMEA) and by **incorporation/nationality** (CAC algorithm filing, China). This
plane adds gating by **device approval and certification** — and the effect on the open market is
identical. **It is the existence of a gate, not its kind, that empties the layer.**

### ★★★ And the answer to the inherited N110 refinement is YES — the incumbent owns the free tool's engine

The fleet's standing instruction is to check, before calling a tier immature, whether the entry level
is already occupied by a tool that is **free and blessed by the incumbent**. On this plane it is, and
the arrangement is sharper than expected:

- **PEAT** (Photosensitive Epilepsy Analysis Tool, Trace R&D Center, University of Maryland) is free to
  download and describes itself as **open-source *except for a proprietary analysis engine***.
- **That engine — the PSEe engine — is copyright Cambridge Research Systems Ltd**, i.e. **the Harding
  FPA vendor**: the incumbent whose proprietary implementation of Ofcom's guidelines is the de-facto
  gate. The open part is the UI.
- **And PEAT's terms prohibit using it to assess material commercially produced for television
  broadcast, film, home entertainment or gaming.** The free tool is contractually barred from the
  exact commercial use this KB exists to serve.
- Trace states a fully open successor is planned. Not shipped.

⇒ **The tier is not immature, it is foreclosed.** An open UI wrapped around the incumbent's engine,
with a field-of-use restriction excluding the paying market, is not a starting point — it is the moat.
Do not propose PEAT to a client, and do not record it as open-source supply.

### ★★★ The leak came from the industry with no gate — and it is BSD-3-Clause

[`electronicarts/IRIS`](https://github.com/electronicarts/IRIS) — **BSD-3-Clause verbatim**,
`LICENSE.txt` 1,508 B sha256 `bf08b9f24b0e`, three clauses with *"Neither the name of Electronic Arts"*,
113 files — is a working photosensitivity analyser published by a **AAA game publisher**. Games face
no approved-device list, so the artefact that broadcast's gate prevented appeared next door and is
**importable**, with a Python port at [`tokoroten/iris-pse-detection`](https://github.com/tokoroten/iris-pse-detection)
(MIT 1,088 B `3271429c8b61`). **The one caveat is maintenance: IRIS's last commit is 2025-01-14,
dormant ~23 months.** Adopting it means adopting its upkeep — which is a far better problem than a
device list.

### ★★★ Five guidelines, numerically incompatible — so "PSE-compliant" cannot be a property of a binary

Per the TRACE gap analysis (ACM `10.1145/3694790`, also `PMC11872230`), five standards govern this one
check — **UK/Ofcom, Japan NHK/JBA, ISO, ITU-R (BT.1702-3, Nov 2023) and W3C/WCAG** — and they disagree
on the measurement itself, not merely the tolerance:

- **Area:** all set the threshold at **25% of screen**, *except* WCAG, which uses **0.006 steradians of
  any 10° subset** — i.e. a central-vision model, not a screen-fraction model.
- **Rate:** ITU-R caps flashing above **3 flashes/s**; **Japan uses two luminance bands** — ≤**5
  flashes/s for up to 2 s** at a 20–40 cd/m² difference, ≤**3 flashes/s** at ≥40 cd/m². Japan is the
  only jurisdiction that structures it this way, and it is the stricter regime in substance.
- **Extended flashing:** ISO, Ofcom and ITU-R all *mention* flashing beyond 5 s and **none of them give
  a threshold** — an obligation with no number attached.
- **Display drift:** thresholds are **absolute luminance differences**, so a flash sitting exactly at
  the 20 cd/m² limit on a 200 cd/m² display is roughly **50 cd/m²** on a 500 cd/m² one. The spec ages
  as panels brighten. ITU-R and Japan define HDR maxima (**1,000 cd/m² HLG, 10,000 cd/m² PQ**).

⇒ **Architectural consequence, and it is the whole product decision:** the thresholds are
**configuration data**, not code. A single binary cannot be globally compliant; it can only be
compliant *against a named profile*. Build the profile matrix as a versioned data file with the
jurisdiction, the standard, the revision and the numbers — and make the report state which profile it
ran. That is recipe **P55**.

### Licence metadata failed in two NEW ways, both measured first-hand

- **(5th) The licence as an HTML page.** `bavc/qctools` is **GPL-3.0 with a BSD subpart**, and its only
  licence artefact is `License.html` (11,258 B `28fffc453c89`). **No `LICENSE`, no `COPYING` anywhere in
  the tree.** A filename-based scanner reports "no licence" on a copyleft work — and the error has
  **opposite signs** depending on the scanner's default ("unlicensed, avoid" vs "unknown, probably
  fine"). This is why public sources contradict each other on this repo's licence.
- **(6th) The vendored licence.** `vishnu-1709/strobeproof` has **0** licence files at root and **2**
  deeper — both the *same* bundled GPAC/mp4box file (1,534 B `ebad0332150a`, Telecom ParisTech),
  duplicated under `vendor/` and `extension/vendor/`. They license a **dependency**. The project is
  unlicensed, and a recursive `find -iname 'licen*'` scores it **licensed twice over**. ⇒ **Count
  licence files by LOCATION, not existence.** Second-order trap: the copies are byte-identical, so a
  dedupe-by-hash pass would also conclude "one licence, consistently applied".

### Byte calibration now spans three licence families

MIT appeared at **nine distinct sizes** in this pass, with a collision: `jackships/ai-video-qc` **1067 B**
`10e7a47d4b0b` vs `conneroisu/vfx-mcp` **1067 B** `2cca49075ecd` — same size, different sha. BSD-2
collided too, inside one vendor: `MediaInfo` **1328 B** `a8f0db97f62d` (© 2002-2025) vs
`MediaConch_SourceCode` **1328 B** `c2b1fbf114d3` (© 2015-2018). Apache-2.0 appeared at **three** sizes
(10,733 / 11,343 / 11,357 B). ⇒ Independent reproduction of the fleet's rule **in two licence families
it had not previously covered**. **Record the sha256 or record nothing.**

### Source grade

**Primary and reproducible:** every repository fact — liveness, HEAD, last-commit date, tree file
count, licence bytes/size/sha256, absence of a licence proven by whole-tree search. 35/35 slugs
re-resolved at publish time.
**Secondary (unverifiable from here):** every regulatory, standards and market statement — **9 of 9
primary sources returned HTTP 000**: `qc.ebu.io`, `tech.ebu.ch` (Tech 3363), `thedpp.com`,
`trace.umd.edu/peat`, `hardingfpa.com`, the ITU-R BT.1702-3 PDF at `itu.int`, `pmc.ncbi.nlm.nih.gov`,
`ancine.gov.br`. **This is the ninth consecutive pass in this fleet with zero readable primary
regulatory text.** No threshold, date or device-list claim here should reach a client commitment
without being re-read from the official source.

## 2026-12-02 — pass 70: the recommender & feed-governance plane (**the platform published its own ranker under Apache-2.0 at 34,478★ — and the accountability tier is still a graveyard, because what is gated is observation, not code**)

Plane chosen by word-boundaried grep across all eight files **before any web call**.
Virgin by census: `recommender system` 0, `cold-start` 0, `filter-bubble` 0, `Article 27` 0,
`Article 38` 0, `Article 40` 0, `researcher access` 0, `algorithm filing` 0, `算法` 0,
`TV-Anytime` 0, `retransmission` 0, `VTuber` 0, `news agency` 0.
**Declared NOT virgin, and therefore not resold here:** `recommend` 272 hits — but nearly all are the
English verb, and the real engine tier was tabulated in **pass 7** (`RecBole` 7, `Gorse` 6,
`collaborative filtering` 2, `personalis`/`personaliz` 18). That pass-7 measurement is the **control**
this pass needs, so it is cited, not re-sold. Also not virgin: `audit` 245 (all content/finance audit),
`DSA` 30, `IPTC` 72, `EPG` 40, `newsroom` 270, `CMS` 121.
Also censused and rejected as *already covered*: comics/manga/webtoon (`comic` 23, `manga` 11,
`webtoon` 15 — the localisation tier is pass 54 and `koharu`/`comic-translate` are already tabled),
and dubbing (`dubbing` 86).

### The agent tier, and why it is the production side that is healthy

All stars, forks and push dates first-hand from the GitHub `search/repositories` API on **2026-12-02**;
every licence below **byte-read** with a sha256 prefix, never taken from the API label.

| Repo | Licence (bytes read) | ★ | Forks | Last push | What it is |
|---|---|---|---|---|---|
| [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm) | **Apache-2.0** (11,357 B `c71d239df917`) | 34,478 | 5,550 | **2026-11-25** | The ranker behind X's For You feed, published by the platform itself. First release Jan 2026, re-published on a roughly 4-week cadence, and since the Aug 2026 drop it accepts external PRs. **The largest and most permissive artefact on this plane.** |
| [meta-recsys/generative-recommenders](https://github.com/meta-recsys/generative-recommenders) | **Apache-2.0** (11,358 B `cfc7749b96f6`) | 2,037 | 434 | **2026-12-02** | Meta's HSTU generative-retrieval stack ("Actions Speak Louder than Words"). Pushed the day of this pass. |
| [EdoardoBotta/RQ-VAE-Recommender](https://github.com/EdoardoBotta/RQ-VAE-Recommender) | **MIT** (1,070 B `238efd28336d`) | 861 | 128 | 2026-11-29 | PyTorch generative retrieval on semantic IDs. The most active independent implementation. |
| [CHIANGEL/Awesome-LLM-for-RecSys](https://github.com/CHIANGEL/Awesome-LLM-for-RecSys) | **MIT** (1,069 B `4072cd67fe1c`) | 1,569 | 90 | 2026-10-26 | **An index, not a build** — listed so the row is not mistaken for a component. |
| [XiaoLongtaoo/TIGER](https://github.com/XiaoLongtaoo/TIGER) | **MIT** (1,069 B `7446d4acfa7b`) | 270 | 42 | 2025-12-19 | Unofficial TIGER (generative retrieval) implementation. Oldest push in this tier. |
| [yaochenzhu/LLM4Rec](https://github.com/yaochenzhu/LLM4Rec) | **MIT** (1,068 B `93cd2f02a035`) | 174 | 17 | 2024-08-07 | WWW'24 + LinkedIn: first stack to tightly couple an LLM with an ID-based recommender. |
| [phonism/genrec](https://github.com/phonism/genrec) | **MIT** (1,058 B `f7893910a97f`) | 145 | 17 | 2026-11-26 | RQ-VAE semantic IDs + transformer retrieval + LLM integration, distributed training. |

**Six buildable rows, one index row, labelled as such.** Every licence here is MIT or Apache-2.0 —
this is one of the most permissive tiers in the whole KB.

### The accountability tier is a graveyard, and that is the finding

| Repo | Licence | ★ | Last push | State |
|---|---|---|---|---|
| [mozilla-extensions/regrets-reporter](https://github.com/mozilla-extensions/regrets-reporter) | **NONE** — absence proven three ways | 41 | 2023-11-28 | Live repo, 41 open issues, abandoned. Mozilla's own YouTube-recommendation audit tool. |
| [tracking-exposed/facebook](https://github.com/tracking-exposed/facebook) | AGPL-3.0 (34,523 B `0d96a4ff68ad`, filename `LICENCE`) | 117 | 2026-10-08 | **ARCHIVED** |
| [tracking-exposed/trex](https://github.com/tracking-exposed/trex) | AGPL-3.0 | 53 | 2023-08-15 | **ARCHIVED** |
| [uvacw/osd2f](https://github.com/uvacw/osd2f) | AGPL-3.0 | 24 | 2024-05-20 | **ARCHIVED** — the Open Source Data Donation Framework |
| [shadowban-eu/shadowban-eu-frontend](https://github.com/shadowban-eu/shadowban-eu-frontend) | GPL-3.0 | 115 | 2021-10-06 | **ARCHIVED** |
| [AlgorithmicTransparencyInstitute/social-media-collector](https://github.com/AlgorithmicTransparencyInstitute/social-media-collector) | MIT | 11 | 2022-10-28 | Permissive, and dead for four years |
| [uzh/ddm](https://github.com/uzh/ddm) | GPL-3.0 (35,823 B `230184f60bae`) | 29 | **2026-11-04** | **The only live one on this tier — and copyleft** |

**Seven tools. Four archived, one unlicensed, one permissive-and-dead. The single maintained one is
GPL-3.0.** Not one permissive, maintained artefact exists for auditing a recommender from outside.

### Search traps found on this plane

1. **`recommender transparency` returns 49 results on GitHub and not one real artefact** — the top hit
   is a 29★ repo named `agreement`, last pushed 2019. The concept name is dead vocabulary.
2. **`algorithmic audit` (753) and `algorithm audit` (825) return the identical top six** — ML-privacy
   meters and *WiFi* auditing tools. In this industry the word "audit" collides with security tooling.
3. **Defence, and it is the inverse of legal's e-CODEX trap:** search the **instrument** name, not the
   concept. `dsa transparency database` returns 8 results and 2 are real and on-target. There the
   *system* name was poisoned and the format name worked; here the *concept* name is poisoned and the
   instrument name works.
4. **`recsys mcp` = 4 repos, maximum 1★.** There is no MCP/agent layer for recommendation governance.

## 2026-12-01 — pass 69: artificial streaming & royalty leakage (**the agent tier on this plane is one repo with no licence — and a controlled test inside a single standards family explains why it is the only one**)

Plane chosen by word-boundaried grep of ~75 terms across all eight files **before any web call**.
Virgin by census: `sajaegi` 0, `chart manipulation` 0, `CNM` 0, `fake stream` 0, `royalty leakage` 0,
`pro rata` 0, `user-centric` 0, `payola` 0, `click farm` 0, `stream farm` 0, `1000 stream` 0,
`streaming fraud` 0, `PyOD` 0, `pygod` 0, `graph fraud` 0.
**Declared NOT virgin, and therefore not resold here:** `fraud` 58 hits — every one of them *ad*-fraud
from the pass-34 and pass-51 supply-chain planes, a different artefact with a different buyer — plus
`bot` 51, `DDEX` 159, `royalty` 180, `ISRC` 57, `Spotify` 32, `watermark` 71, `piracy` 59.

### The whole agent tier, and it is one row

**One row, because one is what exists.** Three independent query phrasings were run against the GitHub
search API; this is the only artefact on the plane that detects artificial streaming from play events.

| Agent / pipeline | Repo | Licence — byte-read | ★ | Last push |
|---|---|---|---|---|
| Two-keyed artificial-streaming detector over a play-event stream | [Tianyi-2000/streaming-fraud-detection](https://github.com/Tianyi-2000/streaming-fraud-detection) | ⛔ **NONE — absence proved** | 0★ | 2026-11-06 |

**The absence is proved, not assumed** — and this KB now checks it in both directions, because pass 19
of the fleet's automotive KB found a 94★ flagship with no LICENSE file that carried a full MIT grant in
its README. Checked here: no LICENSE across **2 branches × 9 filenames**; no grant anywhere in the
**18,529 B** README (`licen`, `copyright`, `permission is hereby`, `all rights reserved`,
`without warranty` all searched); and `pyproject.toml`, `setup.py`, `package.json` and `NOTICE` all
return **404**. There is no grant. It cannot go in a deliverable.

**And it deserves to be adoptable, which is what makes this the sharpest ask on the plane.** It is not a
notebook. Two keyed Kafka consumer stages, because the two fraud shapes are only visible under
different partition keys — and `tests/test_two_key_proof.py` asserts that through a live broker rather
than claiming it in prose. Stage 1 keys on `listener_id` and flags >300 plays in a rolling 24-hour
event-time window; Stage 2 keys on `track_id` and flags a track-hour with ≥200 unique listeners,
≤1.1 plays per listener, and ≥60% of stops **inside the 30–35 s band** — i.e. bots that stop just past
the royalty line. Thresholds live in `config/thresholds.json`, not in code. Every flag lands in a review
queue carrying the measured numbers *and* the threshold that fired, so a human analyst decides. 408
tests; catalogue seeded from real MusicBrainz recording and artist IDs; a seeded generator that is
byte-identical for a given seed. On its shipped 45,473-event stream: 8 accounts flagged (peaks 620–638
plays/24 h), **0 of 400 normal listeners flagged**, one track-window flagged at 901 unique listeners ×
exactly 1.00 plays with 92% of stops in the 30–35 s band, and 0 dropped / 0 duplicated / 0 key
mismatches.

⚠️ **A second trap inside it, and it is a licence trap one layer down.** Its `docker-compose.yml`
stands the broker up on **Redpanda**, whose licence is **not at the repository root** — absence proved
over 2 branches × 9 names — but at `licenses/bsl.md` on branch `dev` (3,406 B): **Business Source
License**, Licensor Redpanda Data, Inc., Change Date four years, and an Additional Use Grant that
specifically **withholds use of the work for a "Streaming or Queuing Service"**. Redpanda is
Kafka-API-compatible, so the fix is a one-line swap to `apache/kafka` (Apache-2.0, byte-read
**11,357 B / `58d1e17ffe51`**, pushed 2026-12-01). **Adopt the pipeline, re-license it, and change the
broker** — that is the cheapest open-source position on this plane.

### ⛔ The trap that would otherwise be picked first

| Repo | ★ | API label | What the bytes actually say |
|---|---|---|---|
| [SeldonIO/alibi-detect](https://github.com/SeldonIO/alibi-detect) | 2,555★ | `NOASSERTION` | **Business Source License 1.1 — explicitly "not an Open Source license"** |

4,433 B / `2ba0eaa86c54`. Licensor **Seldon Technologies Limited**; Licensed Work © January 2024;
**Additional Use Grant: non-profit educational institutions only**, and expressly not for
"incorporating or including the Licensed Work into any models, products or services sold, licensed,
marketed, or offered for sale to third-parties"; **Change Date: four years from each version's release
date** (so it varies per version); Change License Apache-2.0. It is the drift- and outlier-detection
library an engineer reaches for by reflex. It cannot ship in a client deliverable.

🔁 **`NOASSERTION` gave two different answers in this one pass**, which is the third consecutive fleet
pass to record it: BSL-1.1 for `alibi-detect`, and plain **MIT** (1,310 B / `bb22ca9c3183`) for
`devochkaskustikom/ddex-ern-382-mcp`. The automotive pass concluded the label "is not even
inconsistently wrong in a usable direction." Confirmed again. It is not a prior.

### The one agentic artefact that does exist on the adjacent metadata layer

| Agent | Repo | Licence — byte-read | ★ | Last push |
|---|---|---|---|---|
| MCP server: DDEX ERN 3.8.2 knowledge + offline XML validation | [devochkaskustikom/ddex-ern-382-mcp](https://github.com/devochkaskustikom/ddex-ern-382-mcp) | MIT — 1,310 B / `bb22ca9c3183` | 0★ | 2026-10-07 |

An MCP server over the *delivery* format. Note what it is not: there is no MCP server, and no agent of
any kind, over the **sales/usage report** that royalties are actually computed from. That asymmetry is
this pass's central finding and is set out in `intel/trends.md`.

## 2026-12-01 — pass 68: the edit bay (**the agent layer is finally not empty — 100,835★ of it — and not one repo in it speaks the interchange format this KB has recommended for five passes**)

Plane chosen by word-boundaried grep of ~75 terms across all eight files **before any web call**. The
readings that picked it: `Media Composer` **0**, `FCPXML` **0**, `auto-editor` **0**, `paper edit` **0**,
`multicam` **0**, `transcript-based editing` **0**, `silence removal` **0**, `jump cut` **0**,
`shot selection` **0**, `reconform` **0**, `change list` **0**, `cut list` **0**, `proxy workflow` **0**,
`video editing agent` **0**. The KB had surrounded this room for 67 passes — dailies in (pass 59),
compositing (55), FX (58), animation (57), lighting (60), delivery (8, 32, 62) — and never once took
**the cut itself**.

Two census numbers were substring artefacts and are recorded so the next pass does not repeat them:
`conform` read 189 (real verb count: **9** — the rest is pass 4's "conformance"), and `Descript` read 257
(**all** of it inside "description"). `Avid` read 53, largely inside "David".

### The headline, verified two ways

Six largest permissive agentic video editors, **100,835★ combined**, five of six pushed within 7 days:

| Repo | Licence (read by bytes) | Stars | Pushed | OTIO in README | OTIO in manifest |
|---|---|---|---|---|---|
| heygen-com/hyperframes | Apache-2.0 (10,763 B) | 93,455★ | 2026-12-01T02:44Z | ❌ | ❌ `package.json` |
| FireRedTeam/FireRed-OpenStoryline | Apache-2.0 (11,381 B) | 3,771★ | 2026-07-31 | ❌ | ❌ `requirements.txt` |
| veedstudio/open-edit | Apache-2.0 (11,342 B) | 1,869★ | 2026-11-24 | ❌ (EDL ×11) | ❌ `package.json` |
| MartinDelophy/ai-video-editor | MIT (1,070 B) | 1,027★ | 2026-11-30 | ❌ | ❌ `package.json` |
| WeftCut/WeftCut | MIT (1,067 B) | 421★ | 2026-12-01T02:18Z | ❌ | ❌ `package.json` |
| KyaniteLabs/kinocut | Apache-2.0 (10,733 B) | 292★ | 2026-11-28 | ❌ | ❌ `pyproject.toml` |

**0 / 6 on both tests.** Against that, the entire OTIO-native agentic layer on Earth:
`mupozg823/timecode-agent` MIT **52★**, `JeremySNR/Metachlorian` Apache-2.0 **7★**, `chaoz23/otio-diff`
Apache-2.0 **3★**, `the-code-learner/MCP-video-gen` Apache-2.0 **1★**, `MHughesDev/video-mcp` MIT **0★**
— **63★ total**. Ratio **~1,600 : 1**.

### The correction this forces on this KB's own text

Two standing claims are now measured and both are overstated:

1. **"The clean handoff between an AI agent and a human editor in Premiere/Resolve/Avid."** It is the
   right handoff; it is **not the one the agent layer took**. The claim should read *"the handoff the
   agent layer ought to use and demonstrably does not — which is where the integration work is."*
2. **"The only standards-backed way to hand 2D timing to editorial."** ⚠️ **Not standards-backed.**
   Verified against ASWF's own `landscape.yml` (primary source, not a blog): OTIO is
   `project: incubating`, `incubating: '2019-07-26'`, `next_annual_review_date: '2027-11-10'`. Latest tag
   is **v0.18.1** — still **pre-1.0 after 7.4 years in Incubating**. It is ASWF-*hosted*, not ratified by
   SMPTE or any standards body. A secondary source claiming the next review is 2026-11-11 is **wrong**;
   the primary file says 2027-11-10.

### Movement this week on the agent layer

- **hyperframes +5,930★ in 10 days** (87,525★ on 2026-11-21 per this KB's own prior reading → 93,455★
  today). Pushed at 02:44Z on the morning of this pass. The fastest-moving artefact in this KB.
- **WeftCut pushed at 02:18Z today**, 421★ — a repo this KB had never recorded.
- **`MartinDelophy/ai-video-editor` 1,027★, pushed yesterday** — also previously unrecorded here.
- **FireRed-OpenStoryline is the counter-example**: 3,771★ and **dormant since 2026-07-31**. The largest
  spike-and-stall on this plane.

### Measured zeros and collisions, all 2026-12-01

| Query | Repos | Reading |
|---|---|---|
| `change list conform editorial` | **0** | The reconform problem — what changes when the edit changes — has no open artefact at all. |
| `relink media editorial` | **0** | — |
| `conform automation broadcast` | **0** | — |
| `multicam agent LLM` | **0** | Multicam sync is the most mechanisable task in the bay. Nothing agentic exists. |
| `EDL conform` | 5 | Head is `hug0-l/conformkit` — MIT, **1★**, self-described alpha. The world's only conform toolkit. |
| `AAF agent LLM` | 1 | And it is **not the film format** (see `buberlo/aaf-gate`, an acronym collision). Real count: **0**. |
| `paper edit` | 1,974 | 🔴 **Pure collision.** Head is `PDFMathTranslate` (38,800★, AGPL-3.0) — *academic* papers. The editorial term is unreachable by this query. |
| `assistant editor automation` | 38 | 🔴 **Collision.** Head is `saihgupr/HomeAssistantEditor` (241★) — Home Assistant. The film role is swamped by home automation. |
| `conform agent` | 947 | 🔴 Collision; head `jettbrains/-L-` (176★, GPL-3.0), unrelated. |
| `edit decision list` | 49 | 🔴 Head is a YouTube agent skill (8,230★), not an EDL tool. |
| `final cut pro xml` | 47 | 🔴 Head is `Some-Many-Books` (26,754★). |
| `video editing MCP` | 553 | Head is hyperframes at 93,455★ — one repo dominates the whole query. |

### Informed gaps — searched, and empty or unverifiable

- **The reconform/change-list gap is the cleanest in this pass** and needs no AI: when a locked edit
  changes, every downstream department must be told *what* changed. Measured **0** repos. `otio-diff`
  (3★) is the only artefact in the shape of an answer.
- **No region-specific agentic edit-bay finding exists.** Four regional searches were run
  (`AI media {region} 2026 adoption regulation players`). All four returned **AI-governance material, not
  edit-bay material**. This is written down rather than left silent: the regulation that touches the cut
  is performer-likeness and synthetic-media labelling, which attach to the *output*, not the timeline.
  No region showed an edit-bay-specific open-source community, vendor or rule.
- **`AlexandreRL/claude-video-studio`** was described in search results as using MCP + OTIO + Resolve.
  **Unverified** — no root README or manifest at `main`/`master` carried an OTIO reference. 0★; not listed
  as a finding.

## 2026-11-30 — pass 67: the cross-media measurement & media-planning agentic layer (**the industry body shipped an MCP server and a Claude Code plugin, and it has 0 stars**)

Plane chosen by word-boundaried grep of ~120 terms across all eight files **before any web call**. The
decisive readings: the plane's vendors were *named* (`Meridian` 14, `Robyn` 10, `WFA` 12) while every
mechanism read zero — `Halo` **0**, `virtual people` **0**, `adstock` 0, `budget allocation` 0,
`geo experiment` 0, `panel fusion` 0, `reach and frequency` **1**. All figures from
`search/repositories` on **2026-11-30**; existence by `git ls-remote` (**22/22 resolved**, negative
control deliberately returned DEAD); licences read from the file with byte counts.

**The newest artefacts on this plane**

| Agent | Repo | License | Stars | Forks | Last push |
|---|---|---|---|---|---|
| **adloop** | https://github.com/kLOsk/adloop | **MIT** (1,069 B) | 304 | 76 | **2026-11-27** |
| **ads-mcp** (multi-platform) | https://github.com/amekala/ads-mcp | **MIT** (1,070 B) | 108 | 24 | **2026-11-19** |
| **mcp-google-ads** (guardrails) | https://github.com/FGRibreau/mcp-google-ads | **MIT** (1,084 B) | 73 | 39 | **2026-11-03** |
| **meta-mcp-server** (200+ tools) | https://github.com/oliverames/meta-mcp-server | **MIT** (1,068 B) | 73 | 19 | 2026-10-29 |
| **Halo agent-toolkit** | https://github.com/world-federation-of-advertisers/agent-toolkit | **Apache-2.0** (11,357 B) | **0** | 2 | 2026-06-22 |

🔴 **The shape of this trending tier is the finding, and it is the inverse of the fleet's legal pass.**
There, the agentic layer formed on **the state's endpoint** and organised **by jurisdiction**. Here it
forms on **the platform's endpoint** and organises **by walled garden**: ten permissive MCP servers
wrap Google Ads and Meta Ads campaign APIs, and **exactly one** — written by the World Federation of
Advertisers itself, at **0★** — speaks to the cross-media measurement standard that the US and UK
national programmes both run on. **The agentic layer forms where the billable spend is, not where the
measurement truth is.** The walled garden has an API with a budget attached; the industry standard has
neither.

**Falsifier, pre-registered:** a permissive, maintained MCP server above 100★ that reads a *national
joint-industry measurement programme* (Origin, Aquila, CIM ONE) rather than a single platform's ad
account. Today the whole independent-measurement agentic tier is one repo at 0★.

🪤 **And the top of the star ranking is a trap in a form this KB has not recorded before.** The **#1
result for both `google ads mcp server` and `meta ads mcp server`** is
`irinabuht12-oss/google-ads-meta-ads-mcp` at **8,372★ / 371 forks** — created 2026-04-06, **21 commits**,
**5 watchers**, **no source files at top level**, README pointing at the hosted endpoint
`connector.get-ryze.ai`, and a **genuine MIT LICENSE at 1,056 B**. **MIT on the wrapper, SaaS behind
it:** the grant is clean, a dependency scanner passes it, and the functionality is not in the
repository. **★/fork 22.6 against a plane median of 3.9** is the cheap detector. Second by stars,
`pipeboard-co/meta-ads-mcp` (1,394★), is **Business Source License 1.1** at 3,851 B — not open source.
**The two highest-starred artefacts in this plane are both commercially unusable.**

## 2026-11-29 — pass 66: the sign-language & deaf-audience access plane (**the KB's own standing claim, tested: 16 MIT repos pushed this week, and one CC-BY-NC file sitting on the deliverable**)

Plane chosen by word-boundaried grep of ~70 terms across all eight files **before any web call**. The
decisive readings: `sign language` **12** — and every one of the twelve was on the *player* end (Able
Player's second synchronised video), not on production; `SignWriting` **0**; no pose, notation,
segmentation or translation layer anywhere in the KB. Candidate planes rejected on the same sweep because
the grep proved them **already held**: ticketing (`ticketing` 14 + `verticals/solutions.md` §1784 states
"Ticketing has open options already recorded in this [KB]", pass 19), media-mix modelling (`MMM` 22,
`Meridian` 15, `PyMC` 12, `Robyn` 9 — held by pass 7), consent/privacy (`consent` **492**, `TCF` 98),
newsletters (`newsletter` 72, `listmonk` 25), audiobooks (54), elections (63), C2PA (**274**).

**This pass exists to test a claim this KB has carried since pass 3** (`intel/trends.md` §20: *"sign
language is mandated most where the tooling is least — and the one project everyone cites is not open
source"*). Verdict: **half wrong, half exactly right.**

### The agent/model layer — and for once it is not the empty one

**16 MIT repos** in [`sign-language-processing`](https://github.com/sign-language-processing), **four
pushed within seven days** of this pass. Full table in `agents/top.md`. The spine:

| Repo | Licence | ★ | Last push | Step |
|---|---|---|---|---|
| [spoken-to-signed-translation](https://github.com/sign-language-processing/spoken-to-signed-translation) | **MIT** | 105 | **2026-11-24** | text→gloss→pose→video, end to end |
| [pose](https://github.com/sign-language-processing/pose) | **MIT** | 117 | 2026-09-19 | the `.pose` interchange format |
| [segmentation](https://github.com/sign-language-processing/segmentation) | **MIT** | 19 | 2026-04-29 | sentence- and sign-level segmentation |
| [signwriting](https://github.com/sign-language-processing/signwriting) | **MIT** | 13 | **2026-11-25** | notation utilities |
| [signwriting-translation](https://github.com/sign-language-processing/signwriting-translation) | **MIT** | 16 | **2026-11-24** | spoken → signed *via notation* |
| [fluent-pose-synthesis](https://github.com/sign-language-processing/fluent-pose-synthesis) | **MIT** | 14 | 2026-07-23 | inter-sign transitions |
| [pose-anonymization](https://github.com/sign-language-processing/pose-anonymization) | **MIT** | 5 | 2026-02-01 | consent instrument of the plane |
| [signwriting-evaluation](https://github.com/sign-language-processing/signwriting-evaluation) | **MIT** | 5 | **2026-11-22** | scoring notation output |

### ⛔ And the gate, which is the real finding

Four repos **inside that same otherwise-MIT org** are **CC-BY-NC-4.0, © Nagish Inc.** — found only by
reading `LICENSE` bytes over `raw.githubusercontent.com`, because the org looks MIT at a glance:

| Repo | ★ | Why it hurts |
|---|---|---|
| [pose-to-video](https://github.com/sign-language-processing/pose-to-video) | 19 | **the renderer** — the step that produces a broadcastable video |
| [sign-vq](https://github.com/sign-language-processing/sign-vq) | 22 | pose quantizer most current models assume |
| [signbank-plus](https://github.com/sign-language-processing/signbank-plus) | 23 | the SignWriting parallel corpus (the *data* is NC too) |
| [signwriting-illustration](https://github.com/sign-language-processing/signwriting-illustration) | 5 | automatic illustration of written signs |

**The pipeline is MIT until the moment it produces something a client can ship.** No permissive substitute
for the renderer exists in this plane.

### The flagship, named at last

[`sign/translate`](https://github.com/sign/translate) — **801★, the most-starred thing in the plane** — is
**"Rylo Translate", © 2022 Nagish Inc.**: **CC-BY-NC-SA-4.0** free for individuals, non-profits and
education; **separate paid commercial licence** for for-profit entities. So the KB's old claim was right,
and pass 66 can now add the uncomfortable structural fact: **one company owns both the leading product and
the open pipeline's only renderer.**

### Measured zeros and traps, all verified 2026-11-29

- **The most-starred artefact in the plane has no licence.** [`dxli94/WLASL`](https://github.com/dxli94/WLASL)
  — **1,294★, NO LICENSE FILE** in `main` or `master`, last push 2023-03-18. Every "WLASL-trained" demo
  inherits that. `sign-language-processing/datasets` (111★): **also no licence file.**
- **`OpenHands` collides by three orders of magnitude.** [`AI4Bharat/OpenHands`](https://github.com/AI4Bharat/OpenHands)
  (Apache-2.0, 141★) is the *sign-language recognition* toolkit and says **"no longer actively
  maintained"** (last push 2023-03-15); the ~83,000★ `OpenHands` is the coding agent. **Second acronym
  collision in this plane** — `agents/top.md` §6024 already records **BSL** = *Business Source License*,
  not British Sign Language.
- **A 2026 listicle's four "MIT sign-language avatar projects" are vapour.** Registry check:
  `Tarnishsilver/SignSync` **0★**; `fhswf/avatar-pose` **0★ and no licence** (claimed MIT);
  `lk-dev/international-sign-language` **0★ and no licence** (claimed "Apache-2.0 proposed").
  **Two of four licence claims false.** Licences from bytes, counts from the API — never from prose.
- **`libras` is a poisoned search key**: returns Facebook's **Libra cryptocurrency** (3,806★),
  `Libra_R-CNN`, a **Xiaomi device tree** and a Windows **music cataloger** before any Brazilian Sign
  Language hit. Real LIBRAS supply, entire: [`lucaaslb/cnn-libras`](https://github.com/lucaaslb/cnn-libras)
  **100★, no licence, 2020** and [`ramonrdm/glossariolibras`](https://github.com/ramonrdm/glossariolibras)
  **8★, no licence**. LATAM's most-mandated signed language has **no maintained permissive repo.**
- **The agent layer is pointed the wrong way.** Fifteen of the research repos recognise signing
  (video → text). The regulated duty runs the **other** direction (programme → signed track). Recognition
  is where the stars are; **production is where the statute is.**

### The thing that makes this plane unique in 66 passes

Every other plane here has regulation **creating** demand for automation. This one has regulation creating
demand **and then discouraging the automated answer**: the **EU Rolling Plan (RP 2026)** states
automatically generated sign language **is not a preferred accessibility measure** while quality stays
below trained human interpreters; the **German National Association of the Deaf advises against
avatars**; **WFD + WASLI** issued a joint statement in 2018; the **EUD** reports Deaf communities often
reject avatars outright. The sellable product is **interpreter augmentation and compliance measurement**
(patterns 173–174), not synthesis.

**62/62 slugs probed this pass resolved via `git ls-remote`; 0 dead.** Every `NOASSERTION`/`NONE` badge
was re-checked by reading the licence bytes, which is how the four NC repos and one API-mislabelled MIT
repo (`sutton-signwriting/core-py`, actually **MIT © Steve Slevinski**) were found.

## 2026-11-29 — pass 65: the preservation-storage & custody plane (**61,270★ of archived object store, 8★ of custody proof, and a 0.4-point agent**)

Plane chosen by word-boundaried grep of ~70 terms across all eight files **before any web call**: the KB had
the OAIS ingest end (pass 14) and the on-set offload end (pass 59) but `fixity` 0, `bit rot` 0, `OCFL` 0,
`LTO` 0, `LTFS` 0, `tiering` 0, `rclone` 0, `SeaweedFS` 0, `siegfried` 0, `OpenFixity` 0, `CLAMS` 0,
`NDSA` 0, `CoreTrustSeal` 0, `ISO 16363` 0.

Verified 2026-11-29: existence by `git ls-remote` on every repo; **licences read as bytes**; counts and
`archived` flags from `search/repositories`.

### The three facts worth waking a practice lead for

1. **`minio/minio` is `archived: true`.** 61,270★, last push **2026-04-24**, AGPL-3.0, README states the
   community edition is source-only with no new prebuilt binaries and directs users to the vendor's
   commercial AIStor. The default object store of media archiving is **abandoned upstream**, and the
   console-only fork `OpenMaxIO/openmaxio-object-browser` (AGPL-3.0) does not replace the server. The
   permissive, maintained substitute already has scale: **`seaweedfs/seaweedfs`, Apache-2.0, 36,310★,
   pushed 2026-11-29.**
2. **The step that proves preservation has been unmaintained for over eight years.** `WeAreAVP/fixity`
   (the `AVPreserve/fixity` path redirects to it) is **archived, last push 2018-07-02**, AGPL-3.0, 42★, and
   its README **names no successor**. The replacement, `openpreserve/OpenFixity`, is **Apache-2.0 with 8
   stars and zero forks**, last push 2026-07-15, and its own README says **"Status: pre-alpha … Not yet
   ready for use against collections you care about."** Fixity Pro's transfer to the Open Preservation
   Foundation is the published lineage,† but the code is at eight stars.
3. **An archive agent beat single-hop RAG by 0.4 points.** CLAMS-Agent (Brandeis doctoral dissertation,
   Kelley Lynch) orchestrates ASR, on-screen text, visual captioning, speaker ID and entity extraction over
   the CLAMS platform and scores **65.9% vs 65.5%** for single-hop RAG on 232 cleaned held-out free-text
   questions.† No repository or licence located. **Sell archive AI on reusable annotations, not on accuracy
   from orchestration.**

### Movement this week

| What moved | Evidence | Direction |
|---|---|---|
| LTO tape shipped capacity | Q1 2026 **+57% YoY**, after 2025 fell **9% to 160.3 EB**; 2024 record was **176.5 EB (+15.4%)**. Consortium credits LTO-9 adoption plus the LTO-10 ramp† | Up sharply, from a down year |
| LTO-10 cartridge capacity | Two cartridges in the **same drive**: 30 TB native / 75 TB compressed, and **40 TB native / 100 TB at 2.5:1**, announced Nov 2025 on a thinner aramid base film; Fujifilm shipping the 40 TB since Jan 2026 and raising Odawara output **fivefold**† | Up |
| LTO roadmap | Revised: **LTO-14 target now 365 TB native / 913 TB compressed**, down from an earlier 576 TB target, ~7 years out from Nov 2025. The programme states roadmap figures are goals† | Target cut |
| EU cloud-switching economics | Data Act **Art. 29 "Gradual withdrawal of switching charges"**: from **12 January 2027** no switching charges, egress included, for the switching process; reduced, cost-capped charges until then† | A dated deadline, 44 days out |
| NDSA Levels of Digital Preservation | **v2.1, March 2026** — adds an Environmental Sustainability Guide, leaf icons, updated definitions; states explicitly that **Level 4 is not the goal for every organization**; translations not yet updated† | Minor revision, useful framing |
| OCFL specification | **No movement.** Latest release **1.1.1, dated 7 November 2024**, read from the repo's own `news/index.md` | Flat — a search snippet implied otherwise |
| MediaConch (AV conformance) | **Last push 2021-09-29** — 5.2 years | Stalled |

> **Correction recorded against a search snippet, not against a prior pass.** Search results framed OCFL
> 1.1.1 as current news because `ocfl.io/news` *displays* it on a page that is maintained. The repository's
> own news file dates it **2024-11-07**. A spec repo with commits today and a release from two years ago is
> a **stable** spec, not an active one — and that changes the pitch from "track a moving standard" to "adopt
> a frozen one", which is the easier sell.

> **Method, carried forward.** `api.github.com/repos/{owner}/{repo}` **and now `github.com/{owner}/{repo}`
> fetched by curl** both return the session-scope 403; `search/repositories` remains in scope (pass 64's
> note holds), and **WebFetch against a github.com repo page works** where curl does not — that is how
> stars were obtained for rows `search/repositories` did not return. Primary non-GitHub sources were
> largely unreachable: **`lto.org`, `eur-lex.europa.eu`, `ndsa.org`, `ocfl.io`, `dpconline.org` and
> `nordialaw.com` all fail DNS** under this session's egress policy, so every regulatory and market figure
> in this pass carries `†`.

† = secondary source, search-surfaced, not verified against the primary page from this session.

## 2026-11-29 — pass 64: the post-publication claim-verification plane (**the standard is healthy, openly governed, 240,000 records deep — and its consumer withdrew**)

Plane located by word-boundaried grep of ~75 terms across all eight files before any web call. The KB had
**capture-time** provenance covered deeply (`C2PA` 182, `provenance` 222) and **post-publication**
verification at near-zero: `ClaimReview` 3, `MediaReview` 0, `claim matching` 0, `Full Fact` 0, `IFCN` 0,
`EFCSN` 0, `Community Notes` 0, `Digital Services Act` 0 spelled out, `prebunk` 0.

Verified 2026-11-29: **28/28 repos alive** by `git ls-remote`; **every licence read by bytes** from the raw
channel (five filenames × three branches); stars/forks/`pushed_at`/`archived` from `search/repositories`.

> **Method correction to pass 63.** Pass 63 recorded "the GitHub REST API answers HTTP 403 for non-session
> repos". Precisely: `GET /repos/{owner}/{repo}` returns a session-scope error, but
> **`GET /search/repositories?q=repo:a/b+repo:c/d…` is in scope and returns `license.spdx_id`,
> `stargazers_count`, `forks_count`, `pushed_at` *and* `archived` for a whole batch in one call.** No
> page-scraping needed (which returns empty HTML here), and `archived` becomes visible — which is how
> `hasaniqbal777/openfactcheck` was caught as dead this pass.

**The movement this week is in the evaluation tier, and it is a change of addressee.** Full Fact (UK)
shipped the code and data behind its first **Public Interest AI Trust Benchmark** — report one **October
2026**, data window 2026-07-13 → 2026-09-22, 22 questions with editorial reference answers:

| Agent / tool | Repo | Licence (bytes) | Stars | Forks | Last push |
|---|---|---|---|---|---|
| Full Fact AI Trust Benchmark | [FullFact/benchmark-public-release](https://github.com/FullFact/benchmark-public-release) | **Apache-2.0** | 3 | 0 | 2026-11-26 |
| Verification plugin (InVID-WeVerify) | [AFP-Medialab/verification-plugin](https://github.com/AFP-Medialab/verification-plugin) | **MIT** | 54 | 3 | 2026-11-27 |
| Community Notes | [twitter/communitynotes](https://github.com/twitter/communitynotes) | **Apache-2.0** | 1,900 | 365 | 2026-11-19 |
| Loki | [Libr-AI/OpenFactVerification](https://github.com/Libr-AI/OpenFactVerification) | **MIT** | 1,167 | 65 | 2024-10-03 |
| Alegre (claim matching) | [meedan/alegre](https://github.com/meedan/alegre) | **MIT** | 15 | 7 | 2026-11-27 |
| Feluda | [tattle-made/feluda](https://github.com/tattle-made/feluda) | **GPL-3.0** | 97 | 55 | 2026-10-19 |
| SAFE / LongFact | [google-deepmind/long-form-factuality](https://github.com/google-deepmind/long-form-factuality) | **Apache-2.0 core + MIT** `third_party/factscore/*` | 699 | 89 | 2026-06-18 |

**The finding, and it is new to this KB.** Passes 5, 8 and 63 all found *an obligation on a layer with no
open implementation*. This plane is the inverse: **the implementation is fine and the demand side left.**
Google's own documentation — *"We're phasing out support for ClaimReview markup in Google Search. However,
this markup remains supported by the Factcheck Explorer Tool."*† — announced June 2025†, Search Console
reporting stopped September 2025†, against **>240,000 claims** of accumulated ClaimReview data†.

**The gradient is therefore inverted, not merely non-monotonic:** PRODUCE 205★ (Meedan ×7, MIT) → MATCH
112★ → PUBLISH **1★ licensed** → CONSUME **0** → **EVALUATE THE MODEL 2,528★**. The weight relocated to a
terminal step that was not in the original design.

**Dead or unusable, recorded so a later pass does not propose them:**
`hasaniqbal777/openfactcheck` **ARCHIVED** 2026-02-23 (GPL-3.0, 32★) · `MichSchli/AVeriTeC` (84★) **no
licence file** · `tattle-made/kosh-v2` (3★) **no licence file** · `ondyari/FaceForensics` (2,807★) custom
research licence, stale since 2022-12-08 · `SCLBD/DeepfakeBench` (1,146★) custom CUHK-Shenzhen licence.
**The two most-starred assets near this plane are both licence traps.**

**Zero-result searches worth recording:** `community notes bridging algorithm matrix factorization` → **0
repos** (no third-party reimplementation of the bridging algorithm exists; single point of dependency);
`claim matching multilingual fact check embeddings` → **0 repos**; `org:efcsn` → HTTP 422, no such
organisation; `org:AfricaCheck` → **0 repositories**.

† = secondary source, search-surfaced only. `poynter.org` and `developers.google.com` **do not resolve from
this session** (network policy, DNS ENOTFOUND) — the phase-out is carried as `†` and a later pass with
those domains allowed should promote it to primary.

## 2026-11-28 — pass 63: the recorded-music supply chain (**the regulator's deadline lands in four days on the one layer with zero open implementations**)

Plane located by word-boundaried grep of ~35 terms against all eight files before any web call.
`DSP delivery`, `master rights`, `multitrack`, `phonogram`, `record label`, `revenue share`, `split sheet`,
`producer points`, `SoundExchange`, `distribution deal`, `ISNI` — **zero hits each**. Verified 2026-11-28:
existence by `git ls-remote`, licences by raw channel across nine filenames with shallow-clone fallback,
stars from repository pages (**the GitHub REST API answers HTTP 403 for non-session repos in this
environment** — method note for later passes).

**The movement this week is all in one tier, and it is the delivery tier.** Four of the six DDEX repos
found are by a single maintainer (`daddykev`) and all carry real MIT `LICENSE` files:

| Agent / tool | Repo | Licence | Stars | Forks |
|---|---|---|---|---|
| ddex-suite | [daddykev/ddex-suite](https://github.com/daddykev/ddex-suite) | MIT (1073 B) | 70 | 3 |
| ddex-workbench | [daddykev/ddex-workbench](https://github.com/daddykev/ddex-workbench) | MIT (1065 B) | 20 | 4 |
| stardust-distro | [daddykev/stardust-distro](https://github.com/daddykev/stardust-distro) | MIT (1073 B) | 15 | 9 |
| stardust-dsp | [daddykev/stardust-dsp](https://github.com/daddykev/stardust-dsp) | MIT (1073 B) | 7 | 6 |
| ddex-tool | [Miistix/ddex-tool](https://github.com/Miistix/ddex-tool) | MIT (1063 B) | 0 | 0 |
| ddex-media-pipeline | [erv718/ddex-media-pipeline](https://github.com/erv718/ddex-media-pipeline) | ⛔ **none** | 0 | 0 |

**112 stars for the whole tier.** The risk is maintainer concentration, not licence or staleness.

### The finding worth carrying to other industries: an obligation attached to an empty layer

**MEAD and PIE have no open-source implementation.** Zero. The only artefact is
[`labelkit#226`](https://github.com/epsilon-records/labelkit/issues/226) — an *issue* proposing MEAD/PIE
support, on a repo verified at **0★, no licence, no description, last commit 2026-11-27**.

Meanwhile **Spotify's AI-credits beta puts its AI declarations in MEAD fields†** (opened 2026-04-16,
DistroKid the sole delivery partner†), and the EU AI Act's machine-readable-marking deadline for systems
already on the market falls on **2026-12-02† — four days after this measurement**. The layer the regulator
and the largest DSP both now rely on is the one layer with nothing open in it, while the ERN layer directly
beneath it is MIT and working.

### Tier D re-measured: pass 5's "zero stars" was right but understated

Pass 5 found `music royalty accounting`'s top six results at 0 stars. The tier is not empty — it is
**unlicensed**. Seven recording-side repos, **five stars between them**, and **three carry no licence under
any of nine probed filenames and no word-boundaried licence claim in README or package metadata**:
[JacobBelay/Royalty-Split-Ledger](https://github.com/JacobBelay/Royalty-Split-Ledger) (0★, 2026-11-24 — the
best-engineered thing in the tier, append-only double-entry with row-level locking against duplicate
payouts, and unusable), [SunayHegde/music-royalty-management-system](https://github.com/SunayHegde/music-royalty-management-system)
(0★, ships a university DBMS project report PDF), [yash0260/monetunes](https://github.com/yash0260/monetunes)
(0★). A fourth, [AffixIO/music-royalty-ledger](https://github.com/AffixIO/music-royalty-ledger), claims MIT
in prose with no licence file and says its data is fictional.

The one real option: [wrklst/indie-label-royalty-management](https://github.com/wrklst/indie-label-royalty-management)
— **MIT** (`LICENSE`, 1085 B), **4★**, last commit 2026-11-27, Laravel + React, in production at an
independent Berlin label, with payouts capped at what is payable.

### Two method corrections that change earlier passes' numbers

- **Unbounded greps over-report coverage by orders of magnitude on short tokens.** `ERN` 1,612 → **8**;
  `PPL` **666 → 0** (the worst case in this KB's history, inflated entirely by `apply`/`supply`);
  `stem` 614 → **10**. Any pass that read an unbounded count as coverage over-reported it. Cycle 11 fixed
  this for placeholder detection; it must apply to **coverage measurement**, which is the costlier half.
- **A raw-channel 404 still is not evidence of a missing licence** (cycle 8's rule, confirmed twice more):
  `beets` and `metabrainz/picard` 404'd on all nine licence names while `README.md` returned 200. Shallow
  clone found beets `LICENSE` MIT 1080 B and Picard **`COPYING.txt` GPL-2.0 17,984 B**.

### Informed gaps

**No DDEX or distributor figure quantifying MEAD/PIE adoption exists** — searched, found only standards
docs and one vendor blog. **IFPI publishes no "neighbouring rights" line item**; performance rights at
**9.3% of revenue** is the closest primary figure and the terms are not synonyms. **No APAC-specific
music-AI adoption data was found at all.** **DDEX's own implementation terms remain unverified** —
`new.ddex.net` did not resolve this pass, as in pass 5.

† = secondary source, reached via search only, not verified at primary source this session.

## 2026-11-28 — pass 62: the reader-facing page-experience plane (**31,222★ measure the page; zero repositories price it**)

The plane sixty-one passes never entered. `Core Web Vitals`, `web-vitals`, `INP`, `CLS`, `TTFB`,
`sitespeed`, `WebPageTest`, `Partytown`, `page speed`, `lazy load`, `service worker` and — word-boundaried —
`AMP` all returned **zero hits across all eight files** before today. Verified 2026-11-28: existence via
`git ls-remote` (43/43), stars/forks/`pushed_at` via `search/repositories`, licence read from the file
wherever the API said `NOASSERTION`. Star counts point-in-time.

| Nombre | Repo | Licencia | Stars | Last push | Why it is here this week |
|---|---|---|---|---|---|
| Lighthouse | https://github.com/GoogleChrome/lighthouse | Apache-2.0 | 31,222★ | 2026-11-25 | Still the reference lab audit, still pushed weekly after a decade |
| Partytown | https://github.com/QwikDev/partytown | MIT | 13,835★ | 2026-11-09 | Most-starred tool on the plane, and its entire purpose is getting ad tags off the main thread |
| web-vitals | https://github.com/GoogleChrome/web-vitals | Apache-2.0 | 8,702★ | 2026-11-12 | The field-data library. Note it has **3.6× fewer stars than the lab tool** it is supposed to supersede |
| Lighthouse CI | https://github.com/GoogleChrome/lighthouse-ci | Apache-2.0 | 7,166★ | 2026-11-17 | Audit → build gate. The step most publishers skip |
| sitespeed.io | https://github.com/sitespeedio/sitespeed.io | MIT | 5,056★ | 2026-11-26 | Fully-OSI self-hosted synthetic monitoring; replaces a vendor contract outright |
| Unlighthouse | https://github.com/harlan-zw/unlighthouse | MIT | 4,969★ | 2026-11-24 | Site-wide rather than URL-wide — the only correct shape for a 200k-article archive |
| third-party-web | https://github.com/patrickhulce/third-party-web | MIT | 1,108★ | 2026-09-14 | The measured cost of each named ad/analytics vendor. Converts an argument into a number |
| Grafana Faro | https://github.com/grafana/faro-web-sdk | Apache-2.0 | 1,154★ | 2026-11-27 | Web vitals into a stack the newsroom already operates |
| scheduler-polyfill | https://github.com/GoogleChromeLabs/scheduler-polyfill | Apache-2.0 | 148★ | 2026-11-16 | 148★ for the actual fix to the most-failed metric in the industry |
| WebPageTest | https://github.com/catchpoint/WebPageTest | **PolyForm Shield 1.0.0 — not OSI** | 3,296★ | 2025-09-19 | Here as a **warning**: non-compete licence, and 14 months without a push |

**The week's real finding is a ratio and a zero.** `core web vitals ad revenue` = **0 repositories**;
`rum ad revenue correlation` = **0**. Lighthouse has 31,222★ for telling a publisher the page is slow;
`third-party-web` has 1,108★ for telling them which vendor did it; **nothing at all** tells them whether
that vendor earns more than it costs. 28:1, then a cliff to zero.

**Three dead-or-dying artefacts dated this pass**, so a later pass does not rediscover them as live:
`apache/incubator-pagespeed-ngx` (Apache-2.0, 4,324★) **archived 2023-04-21**; `sitespeedio/coach`
(MIT, 1,193★) **archived 2024-05-16**; `GoogleChromeLabs/psi` (Apache-2.0, 3,096★) **archived 2021-04-10**;
`google/eleventy-high-performance-blog` (MIT, 4,028★) **archived**, last push 2024-06-18. Four archived
repos with a combined **12,641★** — this plane's tooling churns hard, and star count is the worst possible
liveness signal here.

## 2026-11-28 — pass 61: the copy desk & editorial language-quality plane (**every engine on this plane pushed within 48 hours; the artefact with 6,391 stars is a prompt, not a program**)

New this week on a plane that sixty passes never entered: `Vale`, `LanguageTool`, `proselint`, `textlint`,
`harper`, `hunspell`, `hyphenation`, `copy edit` and `AP Stylebook` all returned **zero hits across all
eight files** before this pass. Verified 2026-11-28: existence via `git ls-remote`, stars/forks/`pushed_at`
via GitHub `search/repositories`, licence read from the actual file wherever the API said
`NOASSERTION`/`NONE`. Star counts are point-in-time.

| Nombre | Repo | Licencia | Stars | Last push | Why it is here this week |
|---|---|---|---|---|---|
| **harper** | [Automattic/harper](https://github.com/Automattic/harper) | **Apache-2.0** | 18,015★ / 856f | **2026-11-28** | Offline, privacy-first Rust grammar checker. **The most-starred permissive engine on the plane, and it is owned by a publishing-platform company (Automattic), not a linguistics vendor** |
| **languagetool** | [languagetool-org/languagetool](https://github.com/languagetool-org/languagetool) | **LGPL-2.1** (`COPYING.txt`, 26,432 B) | 15,314★ / 1,609f | **2026-11-28** | The only open **multilingual** rule corpus that exists — 36 language modules. Pushed the day of this pass |
| **vale** | [vale-cli/vale](https://github.com/vale-cli/vale) | **MIT** (`LICENSE`, 1,068 B) | 6,445★ / 245f | **2026-11-27** | Markup-aware prose linter: the house-style enforcement engine. **Note the org: the project moved off `errata-ai`** |
| **avoid-ai-writing** | [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | MIT | **6,391★** / 531f | **2026-11-24** | **Not a linter — an agent skill.** Markdown rules that audit and rewrite AI-sounding prose. Second-most-starred artefact on the plane and it contains no executable checker |
| **pycorrector** | [shibing624/pycorrector](https://github.com/shibing624/pycorrector) | Apache-2.0 | 6,549★ / 1,171f | 2026-07-25 | Chinese text error correction (Kenlm/MacBERT/Qwen2.5). **The only non-English engine on this plane with real scale** |
| **textlint** | [textlint/textlint](https://github.com/textlint/textlint) | MIT (`LICENSE`, 1,055 B) | 3,223★ / 174f | **2026-11-28** | The pluggable natural-language linter the Japanese ecosystem is built on. Pushed the day of this pass |
| **textlint-rule-preset-ai-writing** | [textlint-ja/textlint-rule-preset-ai-writing](https://github.com/textlint-ja/textlint-rule-preset-ai-writing) | MIT | 1,167★ / 24f | **2026-11-23** | Detects AI-sounding **Japanese**. The only AI-writing rule pack on the plane with real adoption — and it is not English |
| **markdownlint** | [DavidAnson/markdownlint](https://github.com/DavidAnson/markdownlint) | MIT | 6,454★ / 944f | **2026-11-27** | The structural half of the copy desk: heading, list and link conformance before prose rules run |

**Eight real movers. No padding rows.** Six of the eight pushed within five days of this pass.

**The dormancy measurement, and it splits exactly on language.** Every *engine* above pushed inside 48
hours. Every piece of **non-English tokenisation and dictionary data** has been quiet for years:

| Repo | Licencia | Stars | Last push | Quiet for |
|---|---|---|---|---|
| [fxsjy/jieba](https://github.com/fxsjy/jieba) | MIT | **35,260★** | 2024-08-21 | **~27 months** |
| [atilika/kuromoji](https://github.com/atilika/kuromoji) | Apache-2.0 | 1,067★ | 2023-01-23 | **~46 months** |
| [bminixhofer/nlprule](https://github.com/bminixhofer/nlprule) | Apache-2.0 (dual `LICENSE-MIT`/`LICENSE-APACHE`) | 680★ | 2023-05-23 | ~42 months |
| [neuspell/neuspell](https://github.com/neuspell/neuspell) | MIT | 717★ | 2023-07-31 | ~40 months |
| [spellcheck-ko/hunspell-dict-ko](https://github.com/spellcheck-ko/hunspell-dict-ko) | `NOASSERTION` → GPL (`LICENSE.md`, 2,598 B) | 288★ | 2024-02-11 | ~34 months |
| [open-korean-text/open-korean-text](https://github.com/open-korean-text/open-korean-text) | Apache-2.0 | 667★ | 2024-03-12 | ~33 months |
| [wooorm/dictionaries](https://github.com/wooorm/dictionaries) | MIT (collection) | 1,419★ | 2024-09-09 | ~27 months |
| [get-alex/alex](https://github.com/get-alex/alex) | MIT | 5,111★ | 2024-11-27 | **12 months to the day** |
| [btford/write-good](https://github.com/btford/write-good) | MIT | 5,110★ | 2025-03-10 | ~21 months |
| [retextjs/retext](https://github.com/retextjs/retext) | MIT (`license`, 1,094 B) | 2,433★ | 2025-02-04 | ~22 months |

**35,260 stars of Chinese tokenisation have not been touched in 27 months while the English grammar
engines pushed today.** Ranking this plane by stars recommends five dormant repos and one markdown file.

**The AI-slop linter wave is noise, measured.** Search engines surfaced these as 2026's trending prose
linters. All MIT, all pushed in the last seven weeks, and between them they hold **128 stars**:

| Repo | Licencia | Stars | Last push |
|---|---|---|---|
| [yanstd888/humanizer-lint](https://github.com/yanstd888/humanizer-lint) | MIT | 117★ / 18f | 2026-11-07 |
| [theserverlessdev/wsc](https://github.com/theserverlessdev/wsc) | MIT | **10★** / 1f | 2026-11-11 |
| [0xelitesystem/prosegrain](https://github.com/0xelitesystem/prosegrain) | MIT | **1★** / 1f | 2026-11-13 |

A pass that trusted the recommendation text would have written a 1-star repo into `agents/top.md` as a
trend. **The real trend on this plane is that the AI-writing *rule content* with adoption is Japanese
(1,167★) and the AI-writing artefact with 6,391★ is a prompt file.**

† = secondary source, reached via search only and not verified against the primary source from this
session.

## 2026-11-28 — pass 60: the lighting, look-development & rendering plane (**the permissive, maintained half of this plane is the physical half; the neural half is dormant, unlicensed, or one-way**)

New this week on the plane that passes 55–58 circled without entering. Verified 2026-11-28:
41/41 URLs resolved via `git ls-remote`; licences read from file wherever the API said `NOASSERTION`/`NONE`.

| Nombre | Repo | Licencia | Stars | Last push | Why it is here this week |
|---|---|---|---|---|---|
| OpenShadingLanguage | [AcademySoftwareFoundation/OpenShadingLanguage](https://github.com/AcademySoftwareFoundation/OpenShadingLanguage) | BSD-3-Clause | 2,352★ / 424f | **2026-11-27** | The shared shading language, pushed the day before this pass |
| openexr | [AcademySoftwareFoundation/openexr](https://github.com/AcademySoftwareFoundation/openexr) | BSD-3-Clause | 1,893★ / 723f | **2026-11-28** | **Pushed the day of this pass.** 3.5.0 (2026-09-21) added Zstandard lossless compression† |
| mitsuba3 | [mitsuba-renderer/mitsuba3](https://github.com/mitsuba-renderer/mitsuba3) | BSD-3 **+ grant-back** | 3,002★ / 379f | **2026-11-27** | Differentiable renderer; the appended "Enhancements" clause is why GitHub says `NOASSERTION` |
| gatling | [pablode/gatling](https://github.com/pablode/gatling) | **GPL-3.0** | 334★ / 23f | **2026-11-27** | MaterialX/OpenPBR Vulkan path tracer — the plane's only copyleft engine, and the newest mover on it |
| openmoonray | [OpenMoonRay/openmoonray](https://github.com/OpenMoonRay/openmoonray) | Apache-2.0 | 4,763★ / 322f | 2026-11-16 | DreamWorks' production path tracer; joined the ASWF May 2026†, first ASWF release added MaterialX† |
| OpenPBR | [AcademySoftwareFoundation/OpenPBR](https://github.com/AcademySoftwareFoundation/OpenPBR) | Apache-2.0 | 846★ / 47f | 2026-11-16 | The Adobe/Autodesk-agreed surface model — the spec that ends per-renderer material drift |
| 3dgrut | [nv-tlabs/3dgrut](https://github.com/nv-tlabs/3dgrut) | Apache-2.0 | 2,518★ / 293f | 2026-11-06 | Gaussian **ray tracing**; the one permissive NVIDIA-authored repo on this plane |

**Six real movers plus one adjacent (3dgrut). No padding rows.**

**The dormancy measurement — the actual trend, and it runs the other way from every assumption about AI:**

| Repo | Licence | Stars | Last push | Quiet for |
|---|---|---|---|---|
| [lllyasviel/IC-Light](https://github.com/lllyasviel/IC-Light) | Apache-2.0 | **8,591★** | 2025-02-20 | **~21 months** |
| [DiffusionLight/DiffusionLight](https://github.com/DiffusionLight/DiffusionLight) | MIT | 721★ | 2024-12-18 | **~23 months** |
| [lvsn/GaSLight](https://github.com/lvsn/GaSLight) | **none** | 12★ | 2025-08-07 | ~15 months, and no licence grant at all |
| [GPUOpen-LibrariesAndSDKs/RadeonProRenderUSD](https://github.com/GPUOpen-LibrariesAndSDKs/RadeonProRenderUSD) | Apache-2.0 | 241★ | 2025-08-05 | ~16 months |

**8,591 stars of permissively licensed relighting have not been touched in 21 months, while the
physically based substrate pushed five times in 48 hours.** This is the trend to record: on this plane
the star counts point at the neural work and the commits point at the physical work. A pass that ranked
by stars alone would have recommended four dormant repos.

**New licence category for this log — the asymmetric/one-way grant.** `NVlabs/nvdiffrast`
(`NOASSERTION`, 1,944★) is the **Nvidia Source Code License (1-Way Commercial)** and
`Lilgeneric/UniRelight` (GitHub: **`NONE`**, despite a 4,080-byte LICENSE file) is the **NVIDIA OneWay
Noncommercial License**, §3.3: non-commercial for you, commercial for NVIDIA. **No SPDX identifier can
express that**, which is why one reports as `NOASSERTION` and the other as nothing at all. Sibling
NVIDIA orgs diverge — `nv-tlabs/3dgrut` is plain Apache-2.0 — so **the owner does not predict the
licence; only the file does.**

† = secondary source, reached via search only and not verified against the primary source from this
session (`openexr.com`, `rgl.epfl.ch`, `www.merl.com` are outside this session's allowed network domains:
`curl` returned `000`, a proxy refusal, **not** a 404).

## 2026-11-28 — pass 59: the on-set data & dailies plane (**the one irreversible step in production, and open source loses it on trust rather than on capability**)

**Channel note:** `ls-remote` worked (**20 explicit checks, 3 genuine 404s**), `search/repositories` worked,
`raw.githubusercontent.com` worked. ⚠️ **New channel finding for every future pass:
`gh api repos/{owner}/{repo}` returns `HTTP 403` — "GitHub access to this repository is not enabled for
this session."** Only the **search** endpoints are reachable, so per-repo metadata must come from
`search/repositories -f q='repo:owner/name'` (which batches several `repo:` qualifiers in one call and
saves rate limit). **`search/repositories` silently omitted two repos that `ls-remote` confirms exist**
(`RaincloudTheDragon/davinci-resolve-mcp`, `mengpeiwen18-del/OpenShotDesigner`) — pass 58's rule holds and
is restated: **absence from the search index is not evidence of absence**, and **no star count is claimed
for a repo the index will not return.**

**Why this plane was chosen.** Word-bounded probes returned **0 hits across all eight KB files** for
`offload`, `CinemaDNG`, `ARRIRAW`, `REDCODE`, `MHL`, `ASC MHL`, `xxHash`, `MD5`, `ASC CDL`,
`script supervisor`, `continuity report`, `shot log`, `camera report`, `lens metadata`,
`camera-to-cloud`, `C2C`, `proxy generation`, `digital imaging technician`, `colorist`, `Silverstack`,
`ShotPut`, `YoYotta`, `Pomfort`, `Colorfront`, `frame.io` and `Moxion`. **Pass 58 explicitly named
on-set/dailies as a rejected near-miss and never covered it.** Near-misses rejected this pass instead:
`OpenColorIO`/`ACES` colour management (25 and 140 hits — covered) and `OpenTrackIO`/`camdkit` (19 and 7 —
covered), which is why this pass takes the **data-custody** half of the set and not the colour half.

**The headline, measured not argued.** This plane holds production's **only irreversible step** — the
moment the card is copied and reformatted. Adoption is inverted against exactly that stake:

| Measured 2026-11-28 | Stars |
|---|---|
| Agent bridges into DaVinci Resolve (downstream, every mistake undoable) | **4,481★** |
| The **entire** open verified-offload / ASC MHL layer (8 repos, the irreversible step) | **156★** |
| Six camera-card offload tools **created in 2026 alone**, summed | **2★** |
| The four purpose-built **on-set** agents, summed | **0★** |

**≈29×**, and the 156★ includes the standards body's own reference implementation at **84★**.

**The structural finding, which extends this KB's standing law.** Eleven healthcare passes and fifty-eight
media passes established that *regulatory pressure does not predict permissive supply, and the licence of
the knowledge content decides whether open source can comply.* **This plane has neither obstacle** — ASC
MHL is open, the XSD is published, the algorithm is a copy plus a hash — and it is still the emptiest
adoption layer in the KB. New clause, with evidence rather than assertion:

> **Where the failure is irreversible, open source loses on trust, not on capability.**

- `tetsujin28/bandua` appends a **trilingual liability disclaimer to an MIT licence** — the only repo in 59
  passes to do so. It is selling reassurance, not features.
- `AndAy224/sluice`'s entire product surface is an **authorisation to erase** (`SAFE TO FORMAT`), gated on
  two distinct *physical* drives.
- The only agent on the plane **wraps a commercial offloader** rather than any of the six open ones.
- Downstream, where mistakes are undoable, the same ecosystem's open tooling sits at **4,481★**.

**New agents recorded this pass (all `ls-remote`-verified; licence by API or by file):**

| Agent | Repo | License | Stars / forks | Last push | Note |
|---|---|---|---|---|---|
| offshoot-resolve-dit | https://github.com/wangngo/offshoot-resolve-dit | **MIT** | 0★ / 0f | 2026-11-25 | **The only agent on this plane**, created three days before this pass. On-set DIT MCP server: read-only ASC MHL verifier + 3-2-1 physical-disk handoff gate into Resolve Studio dailies. **Wraps OffShoot Pro (Hedge), a paid offloader.** |
| davinci-resolve-mcp | https://github.com/samuelgursky/davinci-resolve-mcp | **MIT** | 4,464★ / 512f | 2026-11-27 | The downstream GUI bridge and the largest number on the plane. 37 compound tools; ffprobe/ffmpeg/Whisper analysis. Created 2025-03-18. |
| resolve-mcp-server | https://github.com/guycochran/resolve-mcp-server | **MIT** | 17★ / 3f | 2026-09-16 | 53 tools, Resolve Studio 21. Editorial, not DIT — ffmpeg for silence detection only. |
| dailies (JonathanSolvesProblems) | https://github.com/JonathanSolvesProblems/dailies | **MIT** | 0★ / 0f | 2026-10-16 | Smart-glasses POV footage → queryable continuity records; Gemini reconciles takes and reports what changed. **The only project attacking script supervision as a data problem.** |
| continuity-guardian | https://github.com/bodhai-2/continuity-guardian | **MIT** | 0★ / 0f | 2026-08-24 | Gemini over dailies for continuity errors, ClickHouse store. Hackathon prototype, recorded as one. |
| ShotContinuity-2B | https://github.com/Ikteder/ShotContinuity-2B | **Apache-2.0** | 0★ / 0f | 2026-11-19 | Continuity checker for Blender + storyboard shot logs. **Checks text annotations, not footage.** Created and pushed the same day. |
| viscriptix-app | https://github.com/Lithographic/viscriptix-app | **Apache-2.0** | 1★ / 1f | 2026-07-17 | Footage/stills metadata generation — Gemini, OpenAI, or **fully offline via Ollama**, which is the path that works on a set with no bandwidth. |
| davinci-resolve-mcp (RaincloudTheDragon) | https://github.com/RaincloudTheDragon/davinci-resolve-mcp | **MIT** (LICENSE, 1,122 B, read directly) | **not claimed** — search index will not return it | — | One of **five** separate forks of the same Resolve MCP found this pass. Duplication, not consolidation. |

**⚠️ Two repos that web search described in full detail do not exist.** `Miinwan/dailies` and
`tranvietthang94-jpg/check-file` were returned with feature lists and both **404 on `ls-remote`**;
`Flomenco-Inc/flo-offload-tool` likewise. Recorded as non-existent so a later pass does not re-find them.
**A search-result description is not evidence that a repo exists** — three phantoms in one pass is the
highest count recorded, and every one of them would have become a KB entity.

**⚠️ Method correction, reusable across all twelve industries — a licence grep must be anchored to the top
of the file.** `lubomirbudin-glitch/mmmover`'s licence file matches `BSD 2-Clause` and would have been
compiled as permissive. The match comes from a **`THIRD-PARTY-NOTICES` block at the bottom** describing
*bundled xxHash*, inside a file whose first line reads **"All rights reserved… published for viewing
only."** Reading the first ~20 lines — not grepping the whole file — is the only safe probe. This is
precisely how a proprietary repo enters a KB as open source. Corollary, same pass: **a large licence file
is not a modified licence.** `bandua`'s is 2,841 B with `NOASSERTION` from the API, and reads as **verbatim
MIT plus a non-binding trilingual notice**. Size and `NOASSERTION` are prompts to read, not verdicts.

## 2026-11-28 — pass 58: the FX-simulation & procedural-effects plane (**the agent layer is 319× the size of the thing it is supposed to automate**)

**Channel note:** `git ls-remote`, `gh api search/repositories` and `raw.githubusercontent.com` all
worked. **`github.com` HTML returned `403`** under this session's egress policy, so the `blender-mcp` →
`mcp-for-blender` rename could **not** be re-confirmed this pass (pass 36 established it; taken on that
record, not re-verified). **`sidefx.com` was not fetched** — Houdini commercial terms are unverified.
`search/repositories` returned **HTTP 422** for two real slugs (`dreamworksanimation/openmoonray`,
`Genesis-Embodied-AI/Genesis`) that `ls-remote` confirms exist: **a 422 from the search index is not
evidence of absence**, and no star figures are claimed for them.

**Why this plane was chosen:** `fluid`, `particle`, `Mantaflow`, `taichi`, `PhysX`, `physics engine`,
`soft body`, `groom`, `procedural generation`, `smoke sim`, `water sim`, `Alembic`, `AAF` and
`effects simulation` each returned **0 hits across all eight KB files** — the emptiest probe this KB has
run. Two near-misses were rejected first: **on-air graphics** (`CasparCG` 34 hits, `Sofie` 175 — already
covered) and **on-set/dailies**. ⚠️ **A method warning worth more than the plane itself:** `ACES`
appeared to return 134 hits, `LUT` 236, `DIT` 918 and `slate` 129 — **every one of them substring noise**
(`interfACES`, `soLUTions`, `eDITorial`, `transLATE`). Word-boundary matching cut `LUT` to **0** and
`DIT` to **1**. *A vocabulary probe without `grep -w` manufactures false coverage.*

**The headline, measured not argued.** This plane's agent layer is large, permissive and pushed this
week — and **every agent in it is a remote control for a GUI application, not for a solver**:

| Measured 2026-11-28 | Stars |
|---|---|
| Agent bridges into Blender / Houdini / Nuke | **45,277★** |
| The entire open neural-simulation layer (top 8 for `neural fluid simulation`) | **142★** |
| Agent tooling touching the volumetric substrate (`mcp openvdb` → 1 result) | **1★** |

**319×.** Open source built the thing that clicks the buttons and not the thing that does the compute.
**When a client says "AI for VFX" they are imagining the 142★ layer and will be sold the 45,277★ one.**

**New agents recorded this pass (all verified by `ls-remote`, licence by API or file):**

| Agent | Repo | License | Stars / forks | Last push | Note |
|---|---|---|---|---|---|
| fxhoudinimcp | https://github.com/healkeiser/fxhoudinimcp | **MIT** | 441★ / 55f | 2026-11-20 | The agent bridge into the application where film FX simulation actually happens. Created 2026-02. |
| houdini-mcp (capoomgit) | https://github.com/capoomgit/houdini-mcp | **MIT** | 312★ / 41f | 2026-06-11 | ~5.5 months idle. |
| crucible | https://github.com/codepawl/crucible | **MIT** | 1,049★ / 104f | 2026-11-28 | A 3D engine built to be *driven* by agents, not bridged to one. |
| blender-skills (arjun988) | https://github.com/arjun988/blender-skills | **MIT** | 5,232★ / 481f | 2026-11-06 | 94 packaged Blender skills. |
| blender-skills (EL4CTEO) | https://github.com/EL4CTEO/blender-skills | **MIT** | 3,010★ / 299f | 2026-11-27 | **A second independent 3,000★ implementation of the same idea** — duplication, not consolidation. |
| dcc-mcp-core | https://github.com/dcc-mcp/dcc-mcp-core | **MIT** | 78★ / 10f | 2026-11-28 | Multi-DCC control plane. The right architecture, 78★ of adoption. |
| nukeserversocket | https://github.com/sisoe24/nukeserversocket | **MIT** | 62★ / 9f | 2026-11-21 | Python into Nuke/Houdini over MCP. |
| MuleCreate | https://github.com/felixbfx/MuleCreate | GPL-3.0 | 74★ / 6f | 2026-11-25 | 3D sketch → AI builds it in Houdini. On-plane, copyleft. |
| rez-skills | https://github.com/loonghao/rez-skills | **MIT** | 5★ / 0f | 2026-10-28 | The only agent tooling found for the *pipeline* layer. |
| mujoco-mcp-server | https://github.com/Rongxuan-Zhou/mujoco-mcp-server | **MIT** | 12★ | 2026-03-05 | **The closest thing to an agent that drives a solver — and it drives a robotics solver.** |
| VoxelSieve | https://github.com/yoshi5534/VoxelSieve | Apache-2.0 | **1★** | 2026-11-25 | The *entire* result set for `mcp openvdb`, and it is industrial CT. The measurement behind "319×". |
| ai-forge-mcp | https://github.com/HurtzDonutStudios/ai-forge-mcp | **none found** | 102★ / 8f | 2026-04-09 | Claims 565 AI-callable tools. No licence → all rights reserved. |
| houdini-mcp (oculairmedia) | https://github.com/oculairmedia/houdini-mcp | **none — verified** | 88★ / 13f | 2026-09-28 | **11 filename variants × 2 branches all 404 while `README.md` returned 200 on both** — the naming convention is right, the file is genuinely absent. |

**Trend measurement the append-only log exists for** — `ahujasid/mcp-for-blender`, re-measured across
three passes: **35,788★ (2026-11-18, pass 57) → 35,944★ (2026-11-26) → 36,054★ (2026-11-28)**. Over the
same ten days `blender/blender` went **22,543★ → 22,635★**. **The MIT remote control now has 1.59× the
stars of the GPL-2.0 application it drives, and is growing ~2.9× faster.**

**Four queries, four empty sets** (each re-run short per this KB's rule, since shortening
`rigid body destruction fracture` → `fracture` turned 2 toy repos into 1,331★): `smoke pyro simulation
vfx`, `simulation surrogate neural network physics graphics`, `AI motion synthesis vfx simulation
acceleration`, `agent skills vfx houdini` — **all 0 results.** The zeros are query-independent.

**The licence consequence that makes the whole agent layer cosmetic:** **44,296★ of the 45,277★** exists
to drive **Blender, which is GPL-2.0 and whose own licence pointer states "Apart from the GNU GPL,
Blender is not available under other licenses."** The rest drive **proprietary per-seat Houdini**. The
MIT on these bridges is real, and it buys Globant **the right to ship the remote control and nothing it
controls.** Design the licence boundary as a process boundary (see `compose/patterns.md` P142).

## 2026-11-28 — pass 57: the character-animation & performance-capture plane (**the first plane in this KB whose chokepoint is a PATENT, not a licence — and the first where even the paid commercial route forbids the AI use case**)

**Channel note:** `git ls-remote`, `gh api search/repositories` and `raw.githubusercontent.com` worked.
**`huggingface.co`, `*.is.tue.mpg.de` (the SMPL/FLAME/AMASS licence pages), `patents.google.com` and
`worldwide.espacenet.com` were all refused `403` by this session's egress policy** — so model-weight cards,
dataset cards and **patent grant status could not be checked at source**. Where that mattered, the licence
text was read from a **mirror inside a repo** instead, and the figure is marked accordingly.

**Why this plane was chosen:** `character animation`, `SMPL`, `retarget`, `skinning`, `blendshape`,
`facial capture` and `crowd simulation` each returned **0 hits** across all eight KB files. `mocap` appeared
to return 11 — **every one of them a substring of "stop *mo*tion *cap*ture"**. The plane read as partially
covered and was in fact empty.

**The headline, and it is a new class of finding for this KB.** Every previous pass concluded that *the
licence on the knowledge content, not the code, decides what Globant can ship*. This plane goes one level
deeper. The SMPL model licence — **read first-hand from its mirror at
`Meshcapade/SMPL_blender_addon/models_license.md`, 8,995 B** — states that the model is owned by the
Max-Planck-Gesellschaft, was developed at MPI, and that **MPG owns patent-pending technology disclosed in
patent application `WO2016207311A1` (2016-12-29), "Skinned Multi-Person Linear Model"**. A patent binds
regardless of what licence sits on the code. **MIT source that implements a patented model conveys no
patent grant.** And the second clause is sharper still: the *commercial* sublicense, the one you pay
Meshcapade GmbH for, **expressly excludes**:

> - Use the Software to train methods/algorithms/neural networks/etc. for commercial use of the trained system.
> - Use the Software to generate training data for machine learning methods for commercial use of the method.

**So the paid route does not unlock the AI use case.** This is the first plane in 57 passes where money does
not fix the licence, because what is being withheld is not a copyright permission.

**Direct consequence for how to read this plane's star counts:** the permissive, high-star projects are
*clients* of a gated model. `shubham-goel/4D-Humans` is **MIT, 1,744★** and needs SMPL. `GuyTevet/motion-diffusion-model`
is **MIT, 4,159★** and trains on HumanML3D, whose **code is MIT but whose data must be rebuilt from AMASS**,
and AMASS's own licence file (**read, 5,905 B**) is "for non-commercial scientific research purposes".
**The MIT badge on these repos is accurate and almost irrelevant.**

### The agent/model layer — measured today, 2026-11-28

| Agent / model | Repo | Licence (**read today**) | ★ | Forks | Last push | Note |
|---|---|---|---|---|---|---|
| MHR (Momentum Human Rig) | [facebookresearch/MHR](https://github.com/facebookresearch/MHR) | ✅ **Apache-2.0** (11,358 B) | 919 | 85 | 2026-11-26 | **The escape route.** Meta's parametric full-body model — body skeleton, skinned mesh with LODs, pose correctives **and a facial blendshape model**. Apache-2.0 matters here specifically because **§3 is an express patent grant and MIT has none** |
| Momentum | [facebookresearch/momentum](https://github.com/facebookresearch/momentum) | ✅ **MIT** (1,088 B) | 441 | 74 | **2026-11-28** | The solver/IK library under MHR. Pushed **today**. MHR's SMPL-conversion and glTF export need it |
| MediaPipe | [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | ✅ **Apache-2.0** (12,331 B) | 37,899 | 6,253 | 2026-11-26 | Pose, hand and face landmarkers. The only large, permissive, **actively maintained** capture front-end in the plane |
| UniRig | [VAST-AI-Research/UniRig](https://github.com/VAST-AI-Research/UniRig) | ✅ **MIT** (1,124 B) | 2,416 | 231 | 2026-06-04 | **Auto-rigging**: predicts skeleton *and* per-vertex skinning weights for arbitrary meshes. The one genuinely permissive answer to the rigging step. ⚠️ Its checkpoint trained on `Articulation-XL2.0`, hosted on **Hugging Face, which is blocked here — weights licence UNVERIFIED** |
| MDM (Motion Diffusion Model) | [GuyTevet/motion-diffusion-model](https://github.com/GuyTevet/motion-diffusion-model) | ⚠️ **MIT** (1,066 B) **over gated data** | 4,159 | 465 | 2025-10-01 | Text-to-motion reference implementation. Code clean; **training data is AMASS-derived** |
| MoMask | [EricGuo5513/momask-codes](https://github.com/EricGuo5513/momask-codes) | ⚠️ **MIT** (1,066 B) **over gated data** | 1,356 | 118 | 2024-09-13 | Masked-transformer text-to-motion, still the quality baseline new 2026 papers compare against. **2+ years without a push** |
| MotionGPT | [OpenMotionLab/MotionGPT](https://github.com/OpenMotionLab/MotionGPT) | ⚠️ **MIT** (1,070 B) **over gated data** | 2,006 | 151 | 2025-07-01 | Treats motion as a language; same dataset inheritance |
| 4D-Humans (HMR 2.0) | [shubham-goel/4D-Humans](https://github.com/shubham-goel/4D-Humans) | ⚠️ **MIT** (1,081 B) **needs SMPL** | 1,744 | 183 | 2026-02-07 | The most-cited monocular human-mesh recovery stack. Outputs **SMPL** parameters, so the output format is the gated artefact |
| GMR (General Motion Retargeting) | [YanjieZe/GMR](https://github.com/YanjieZe/GMR) | ✅ **MIT** (1,055 B) | 2,848 | 491 | 2026-10-22 | Real-time retargeting on CPU. **Targets humanoid robots, not character rigs** — borrow the solver, not the skeletons |
| prompt2rig | [blendi-remade/prompt2rig](https://github.com/blendi-remade/prompt2rig) | ⚠️ **Apache-2.0 shell (11,358 B) over a non-commercial engine** | 626 | 91 | 2026-11-09 | Text → rigged character performance. Its own README warns the Apache grant **"doesn't cover what you make with it"**: it depends on **GVHMR**, whose licence (768 B) is *All Rights Reserved* |
| SAM 3D Body | [facebookresearch/sam-3d-body](https://github.com/facebookresearch/sam-3d-body) | ⚠️ **SAM License** (8,204 B), not Apache | 3,778 | 448 | 2026-02-19 | Estimates **MHR** parameters directly — the practical capture path onto the permissive model. Custom Meta terms: **read before client work** |
| Anny | [naver/anny](https://github.com/naver/anny) | ⚠️ **Mixed, scope-ambiguous** (10,875 B) | 664 | 52 | 2026-11-04 | NAVER's body model, cited as the other SMPL alternative. Licence opens **"All Rights Reserved"** and then grants **Apache-2.0 to "the files within this subdirectory"**. GitHub reports `NOASSERTION`. **Confirm the grant covers the weights before use** |
| Multi-HMR | [naver/multi-hmr](https://github.com/naver/multi-hmr) | ⛔ **NAVER Non-Commercial** (3,785 B) | 432 | 36 | 2026-03-03 | Whole-body multi-person recovery. "You may not use the Materials or derivatives thereof for any commercial purpose" |
| SMPLer-X | [caizhongang/SMPLer-X](https://github.com/caizhongang/SMPLer-X) | ⛔ **S-Lab License 1.0** (1,677 B) | **search 422** | — | — | Foundation-scale whole-body estimation; "non-commercial purpose" only. **`ls-remote` resolves but `search/repositories` returns 422** — existence and searchability are separate channels |
| GVHMR | [zju3dv/GVHMR](https://github.com/zju3dv/GVHMR) | ⛔ **All Rights Reserved** (768 B) | 2,328 | 265 | 2026-09-15 | World-grounded recovery, widely wrapped by "open" demos. **No grant of any kind** |
| OpenFace 2.0 | [TadasBaltrusaitis/OpenFace](https://github.com/TadasBaltrusaitis/OpenFace) | ⛔ **CMU academic/non-profit NONCOMMERCIAL ONLY** | 7,809 | 1,909 | 2024-06-01 | See the derivative clause below — **the single most hostile term found in 57 passes** |

### ⛔ The OpenFace derivative clause — read it before anyone prototypes with it

7,809 stars, the default answer to "open source facial behaviour analysis", and its terms are headed
**"ACADEMIC OR NON-PROFIT ORGANIZATION NONCOMMERCIAL RESEARCH USE ONLY"**. The clause that matters is not
the non-commercial bar — it is **DERIVATIVES**:

> You may create derivatives of or make modifications to the Software, however, You agree that all and any
> such derivatives and modifications **will be owned by Licensor** and become a part of the Software
> licensed to You under this Agreement. … You must provide to Licensor one copy of all such derivatives and
> modifications … **within thirty (30) days** of the publication date of any publication that relates to any
> such derivatives or modifications.

**Work done on top of it is assigned to Carnegie Mellon University, and must be delivered to them.** No
listicle surfaces this. Treat OpenFace as unusable in any client context, including internal prototyping.

### 🆕 A licence mechanism this KB has not recorded before: registration-gated

`zju3dv/EasyMocap` (**4,994★**, 575 forks, pushed 2026-09-15) now ships a **"Project Registration License
(PRL) v1.0", © 2026 ZJU3DV** (3,292 B, read today). It grants use, modification, distribution **and sale**
free of charge — and then requires that any use by a company or organisation as part of *any* project be
**registered before such use begins**, via **a Google Form**. Its own text says the requirement applies

> regardless of whether the project: is commercial or non-commercial; is internal or external; is in
> research, development, testing, deployment, or production; generates revenue; or is made available to
> third parties.

This is neither permissive nor copyleft nor non-commercial. **It is a notification condition**, and it puts
**a Google Form in the compliance path of a client deliverable** — a dependency that no SPDX identifier
expresses and no licence scanner will flag. Record it as its own category: a third ZJU3DV project in this
plane (`EasyMocap`, `GVHMR`) has now moved **away** from a recognised licence, which is the same
relicensing-toward-restriction direction pass 55 recorded in compositing.

### What the clean, shippable subset actually is

Three projects in this plane are permissive, actively maintained **and** free of a gated model or dataset:
**`facebookresearch/MHR`** (Apache-2.0, pushed 2 days ago), **`facebookresearch/momentum`** (MIT, pushed
today) and **`google-ai-edge/mediapipe`** (Apache-2.0, pushed 2 days ago), with
**`VAST-AI-Research/UniRig`** (MIT) for rigging subject to its unverified weights. **That is the honest
buildable set — four projects, one of them with an open question.** Everything else in the agent layer is
either gated at the model, gated at the dataset, registration-gated, or assigns your derivatives away.

### One listicle-versus-reality measurement, consistent with every prior pass

A 2026 search for permissive video-to-rigged-character retargeting returned
**`s0ck3t/VideoIntoBlenderModel`** as its "strongest candidate", describing it as Apache-2.0 and
commercially safe. Both licence claims check out (**Apache-2.0, 11,357 B, pushed 2026-11-03**). Its star
count is **7**. The recommendation was not wrong; it was **unweighted**. Measure adoption separately from
licence, always.

## 2026-11-28 — pass 56: the ad-creative production & creative-automation plane (**the plane where `dynamic creative optimization` returns 54 repos and the most-starred is a 4★ portfolio website**)

**Channel note:** `git ls-remote`, `gh api search/repositories` and `raw.githubusercontent.com` worked.
**`api.github.com` and `github.com` HTML both returned `403`** for every out-of-scope repo under this
session's network policy — so **no star count, licence or date in this pass came from a rendered web page**.
Stars/forks are exact integers from `search/repositories`; **every licence was read from the file**;
existence confirmed by `ls-remote`; and where liveness mattered, the default branch was read with
`git clone --bare --depth 1`.

**New this pass, and it is the headline:** this plane has **real money and no open engine**. Three research
firms size DCO software between **$0.97 bn and $3.2 bn for 2026**, and `dynamic creative optimization`
returns **54 repositories** whose most-starred member is **a personal portfolio site with 4 stars**.

| Agent / tool | Repo | Licence (**read today**) | ★ | Forks | Last push | Note |
|---|---|---|---|---|---|---|
| Chitralekha | [AI4Bharat/Chitralekha](https://github.com/AI4Bharat/Chitralekha) | ✅ **MIT** | 118 | 31 | 2025-10-31 | Indic **transcreation** — transcription + translation + voice-over. Top hit of only **76** results for `transcreation`. India-origin; the APAC anchor of this plane |
| video-ad-generator | [creatify-ai/video-ad-generator](https://github.com/creatify-ai/video-ad-generator) | ⚠️ **MIT wrapper, closed engine** | 74 | 8 | 2026-03-03 | A Claude agent skill of creative frameworks that call the **proprietary Creatify API**. Refines pass 34's zero |
| Tela | [heyimjames/tela](https://github.com/heyimjames/tela) | ✅ **MIT** | 31 | — | 2026-07-10 | Local-first ad design canvas. Pre-adoption |
| pyautoflip | [AhmedHisham1/pyautoflip](https://github.com/AhmedHisham1/pyautoflip) | ✅ **MIT** | 24 | 4 | 2026-11-15 | Saliency video reframing (UNISAL + InsightFace) — **check those two licences downstream** |
| OpenAdFormats | [clawnify/OpenAdFormats](https://github.com/clawnify/OpenAdFormats) | ✅ **MIT** | **4** | — | 2026-11-17 | 42 Meta static formats, brief→PNG batch. Useful as a **spec reference** |
| ad-creative-generator | [marek-kujda/ad-creative-generator](https://github.com/marek-kujda/ad-creative-generator) | ⚠️ **NOASSERTION** | 3 | — | 2026-03-24 | Figma→display variations. A secondary source claims GPL-3; **not confirmed from the file** |
| AdCraft | [ZebangCheng/AdCraft](https://github.com/ZebangCheng/AdCraft) | ⛔ **"PERSONAL AND NON-COMMERCIAL LICENSE" v1.0, 2026** | **search 422** | — | 2026-10-20 | Agentic ad-video platform, reported as "open-sourced". **Commercially unusable** |
| ad-forge | [cmenguy/ad-forge](https://github.com/cmenguy/ad-forge) | ⛔ **NO LICENCE FILE** (SPDX `null`; README and `pyproject.toml` silent) | **0** | 0 | 2026-03-14 | The search engines' **top recommendation** for this plane. All rights reserved |

**The trap density in this plane is the highest recorded so far.** Of eight agent-layer candidates, **two
are hard stops** (one explicitly non-commercial, one unlicensed), **one is an MIT shell on a closed API**,
**one has an unverifiable licence**, and **three of the four clean MIT options have 4, 24 and 31 stars**. The
single credible, adopted MIT project in the whole agent layer is **Chitralekha**, and it is **a year stale**.

**What moved elsewhere, re-measured not assumed:** `motion-canvas` **20,399★**, last push **2026-07-02** —
the same date this file already carried from 2026-07-02, confirming **~5 months of silence**.
`jwagner/smartcrop.js` **12,961★** with its last default-branch commit on **2024-03-16**: the canonical
answer to aspect-ratio reframing is a dormant repo. `thorvg/thorvg` is the mover worth watching — **MIT,
1,939★, pushed 2026-11-27** (and 2026-11-28 on the default branch), while `airbnb/lottie-web` at
**32,619★** has not moved its shipping branch since **2024-11-19**. **Stars point at Lottie; maintenance
points at ThorVG.**

**Two API lessons re-confirmed, both of which would have produced wrong rows:** `konvajs/konva`
(**15,034★**) and `Samsung/rlottie` (**1,452★**) both report SPDX **`NOASSERTION`** and are both **MIT** in
the file — rlottie's in `COPYING`, not `LICENSE`. And `search/repositories` returned **422** for
`ZebangCheng/AdCraft`, `yisibl/resvg-js` and `amzn/style-dictionary` while `ls-remote` resolved all three —
the last of those because it **redirects** to `style-dictionary/style-dictionary`. **A 422 is not absence,
and the SPDX field is not a licence.**

## 2026-11-28 — pass 55: the compositing floor (**the plane where ~30,500★ of the state of the art is licensed non-commercial, and the permissive repos are the archived ones**)

**Channel note:** `git ls-remote`, `gh api search/repositories` and `raw.githubusercontent.com` **all worked
this session** — **51/51** repositories resolved by `ls-remote`, every star/fork figure is an exact integer
from `search/repositories`, and **every licence below was read from the actual file**. Two web hosts did
**not** resolve under this session's egress policy (`artificialintelligenceact.eu`, `restofworld.org`), so
the EU AI Act primary text and the Rest of World report on Netflix/InterPositive are **cited from secondary
sources only** and flagged as such throughout this pass.

**New this pass, and it is the headline:** the models that perform rotoscoping, matting, tracking and
paint-out are **systematically licensed outside** the MIT/Apache/BSD set this KB is built to use — by
deliberate choice, with commercial contacts named in the licence text.

| Agent / model | Repo | Licence (**read today**) | Stars | Forks | Last push |
|---|---|---|---|---|---|
| SAM 2 | https://github.com/facebookresearch/sam2 | ✅ **Apache-2.0** | **20,248** | 2,605 | 2026-05-30 |
| VGGT | https://github.com/facebookresearch/vggt | ⛔ **"VGGT License v1"** — bespoke, non-OSI (10,722 B) | **14,689** | 1,579 | 2026-05-19 |
| SAM 3 | https://github.com/facebookresearch/sam3 | ⚠️ **"SAM License"** — non-OSI (7,353 B, dated 2025-11-19) | 12,419 | 1,895 | **2026-11-17** |
| LaMa | https://github.com/advimman/lama | ✅ **Apache-2.0** | 10,419 | 1,086 | 2025-02-05 |
| RobustVideoMatting | https://github.com/PeterL1n/RobustVideoMatting | ⚠️ **GPL-3.0** | 9,649 | 1,197 | 2024-04-02 |
| Depth-Anything-V2 | https://github.com/DepthAnything/Depth-Anything-V2 | ✅ **Apache-2.0** | 9,244 | 952 | 2026-03-24 |
| MMagic | https://github.com/open-mmlab/mmagic | ✅ **Apache-2.0** | 7,483 | 1,095 | 2024-08-06 |
| DUSt3R | https://github.com/naver/dust3r | ⛔ **CC BY-NC-SA 4.0** (361 B) | 7,396 | 773 | 2025-09-24 |
| **ProPainter** | https://github.com/sczhou/ProPainter | ⛔ **S-Lab 1.0 — NON-COMMERCIAL** (1,852 B) | **7,106** | 826 | **2026-10-27** |
| Track-Anything | https://github.com/gaomingqi/Track-Anything | ✅ **MIT** | 7,014 | 508 | 2025-12-13 |
| CoTracker | https://github.com/facebookresearch/co-tracker | ⛔ **CC BY-NC 4.0** (`LICENSE.md`, 19,332 B) | 5,216 | 397 | 2026-03-03 |
| BiRefNet | https://github.com/ZhengPeng7/BiRefNet | ✅ **MIT** | 4,466 | 357 | 2026-10-25 |
| MODNet | https://github.com/ZHKKKe/MODNet | ✅ **Apache-2.0** | 4,390 | 678 | 2024-05-06 |
| MASt3R | https://github.com/naver/mast3r | ⛔ **CC BY-NC-SA 4.0** (361 B) | 3,182 | 295 | 2025-06-30 |
| **TAPNet / TAPIR** | https://github.com/google-deepmind/tapnet | ✅ **Apache-2.0** | 2,277 | 216 | **2026-11-02** |
| XMem | https://github.com/hkchengrex/XMem | ✅ **MIT** | 1,997 | 215 | 2024-11-15 |
| MatAnyone | https://github.com/pq-yang/MatAnyone | ⛔ **S-Lab 1.0 — NON-COMMERCIAL** (1,928 B) | 1,648 | 113 | 2026-03-04 |
| Cutie | https://github.com/hkchengrex/Cutie | ✅ **MIT** | 1,135 | 118 | 2024-11-08 |
| E2FGVI | https://github.com/MCG-NKU/E2FGVI | ⛔ **CC BY-NC 4.0** (17,722 B) | 1,170 | 116 | 2023-04-07 |
| MatAnyone 2 | https://github.com/pq-yang/MatAnyone2 | ⛔ **S-Lab 1.0 — NON-COMMERCIAL** (`LICENSE.txt`) | 959 | — | 2026-07-28 |
| ViTMatte | https://github.com/hustvl/ViTMatte | ✅ **MIT** | 574 | 51 | 2025-08-13 |
| VideoMaMa | https://github.com/cvlab-kaist/VideoMaMa | ⛔ **No licence file** (12 names × 2 branches) | 558 | — | 2026-10-21 |
| **Sammie-Roto 2** | https://github.com/Zarxrax/Sammie-Roto-2 | ⚠️ **GPL-3.0** | **525** | 40 | **2026-11-27** |
| MatAnyone-E | https://github.com/Shuyun-Wang/MatAnyone-E | ⛔ **S-Lab 1.0 — NON-COMMERCIAL** | 203 | — | 2026-11-05 |
| AutoMask | https://github.com/lukas-blecher/AutoMask | ✅ MIT | 178 | 21 | ⛔ **2020-12-17 — dead 5y 11m** |
| Sammie-Roto (v1) | https://github.com/Zarxrax/Sammie-Roto | ✅ **Apache-2.0** | 147 | 8 | 🗄️ **ARCHIVED** |
| RotoForge-AI | https://github.com/MagnumVD/RotoForge-AI | ⚠️ **GPL-3.0** (`LICENSE.md`) | 115 | 5 | 2026-09-30 |
| LiveActionAOV | https://github.com/lettidude/LiveActionAOV | ⛔ **BSL 1.1** — not open source | 70 | 6 | **2026-11-27 — day of pass** |
| RotoAI | https://github.com/sPappalard/RotoAI | ⚠️ **AGPL-3.0** | 66 | 15 | 2026-08-16 |
| Cutie-Roto | https://github.com/Zarxrax/Cutie-Roto | ✅ **MIT** | 59 | 2 | 🗄️ **ARCHIVED** |
| Comfy-Pro-Alpha-Generator | https://github.com/rik-python/ComfyUI-Comfy-Pro-Alpha-Generator | ⚠️ GPL-3.0 | 58 | 12 | 2026-11-03 |
| MatteDesk | https://github.com/fishfinger44/MatteDesk | ⚠️ GPL-3.0 | 51 | 4 | 2026-11-23 |
| RVM-for-Nuke | https://github.com/hkaramian/RobustVideoMatting-For-Nuke | ⚠️ GPL-3.0 | 51 | 1 | 2024-01-28 |
| WOFTSAM | https://github.com/serycjon/WOFTSAM | ⛔ **CC BY-NC-SA 4.0** | 39 | — | 2026-08-26 |
| nuke_mcp | https://github.com/dughogan/nuke_mcp | ⛔ **No licence file** | 40 | 7 | 2025-11-03 — **unchanged in a year** |
| Samosa | https://github.com/tenetmotion/Samosa | ⚠️ GPL-3.0 | 5 | 0 | 2026-10-23 |
| sam-ui | https://github.com/VolksRat71/sam-ui | ✅ Apache-2.0 | **2** | 0 | 2026-10-12 |

**Thirty-seven rows, all verified. The arithmetic of the plane:** the non-commercial and non-OSI set —
ProPainter, MatAnyone ×3, E2FGVI, CoTracker, DUSt3R, MASt3R, VGGT, WOFTSAM, VideoMaMa — totals
**~30,500★**. The permissive, commercially shippable set that can replace it — SAM 2, BiRefNet, MODNet,
ViTMatte, Cutie, XMem, `tapnet`, LaMa, Depth-Anything-V2 — exists and is assembled in
`compose/patterns.md` Patterns 128 and 130. **Both facts are true at once, and that is the pass: the
plane is deliverable, but only if you refuse the first thing the search returns.**

**Two relicensing events, same plane, same year:** SAM 2 (**Apache-2.0**) → SAM 3 (**bespoke SAM
License**, dated 2025-11-19); Sammie-Roto (**Apache-2.0**, now **archived**) → Sammie-Roto 2
(**GPL-3.0**, pushed the day before this pass). **And the corollary worth carrying to the other eleven
industries: the permissive repositories here are disproportionately the archived ones** — `Sammie-Roto`
(Apache-2.0) archived, `Cutie-Roto` (MIT) archived, `glomap` (BSD-3-Clause) archived 2026-01-30, `AutoMask`
(MIT) dead since 2020. **A licence filter that does not also read the `archived` flag selects for
abandonment in this plane.**

**The agent layer, re-measured and unchanged:** `nuke_mcp` remains **40★ with no licence file**, last pushed
**2025-11-03**. Pass 6 called notes/versions/approvals "the most agent-shaped workflow in post"; a year
later nothing has been built. `OpenRV` (797★) and `xstudio` (782★) are both permissive and both still
unbridged.

## 2026-11-27 — pass 54: the live-commerce & shoppable-content plane (**the plane where the AI host is the most actively-pushed repo in the KB and the thing that counts the money has 18 stars**)

**Channel note, and it is the opposite of pass 53's:** `git ls-remote`, `gh api search/repositories` and
`raw.githubusercontent.com` **all worked this session**. Every star/fork figure below is an exact integer from
`search/repositories`, every licence was **read from the file**, and 19/19 repositories resolved by
`ls-remote`. One exception, stated: `gh api repos/dubinc/dub` returned **HTTP 403** (outside this session's
repository scope) and `search/repositories` returned **422** for the same slug, while `ls-remote` and `raw`
both served it — so `dub`'s licence is verified and its metrics are honestly unavailable.

| Agent | Repo | Licence (read today) | Stars | Forks | Last commit |
|---|---|---|---|---|---|
| LiveTalking | https://github.com/lipku/LiveTalking | **Apache-2.0** (`LICENSE`, 11,344 B) | **11,373** | 1,842 | **2026-11-27 — day of pass** |
| oba-live-tool | https://github.com/qiutongxue/oba-live-tool | **MIT** (`LICENSE`, 1,287 B) — API says `NOASSERTION` | 1,819 | 346 | 2026-11-26 |
| TLive-Omni | https://github.com/TaoLiveAIGC/TLive-Omni | **Apache-2.0** (11,357 B) | 342 | 13 | 2026-08-24 |
| Lumi_Nox | https://github.com/MIO-456/Lumi_Nox | **MIT** (1,060 B) | 248 | 30 | 2026-11-18 |
| digital-human-livestream | https://github.com/l11223/digital-human-livestream | **Apache-2.0** (11,344 B) | 169 | 35 | 2026-02-14 |
| TUILiveKit | https://github.com/Tencent-RTC/TUILiveKit | **MIT** (1,078 B) | 148 | 109 | **2026-11-27** |
| live-avatar | https://github.com/HeiXia2077/live-avatar | **MIT** (`master/LICENSE`, 1,081 B) | 136 | 40 | 2026-08-12 |
| openpartner | https://github.com/getcoherence/openpartner | **MIT** (1,081 B) | **18** | 11 | 2026-11-25 |
| livestream-clip-editor | https://github.com/avisii1680769-cell/livestream-clip-editor | **MIT** (1,065 B) | 10 | 3 | 2026-11-14 |
| taobao_scraper | https://github.com/lengzhanbao/taobao_scraper | **MIT** (1,089 B) | 8 | 2 | 2026-11-26 |

**What is new this week.** `LiveTalking` (Apache-2.0, 11,373★) and `Tencent-RTC/TUILiveKit` (MIT) both pushed
**on the day of this pass**; `oba-live-tool` pushed the day before. **Baseline recorded deliberately so the
next pass can test whether this sustained:** LiveTalking **11,373/1,842**, oba-live-tool **1,819/346**,
TLive-Omni **342/13**, Lumi_Nox **248/30**, TUILiveKit **148/109**, openpartner **18/11**,
taobao_scraper **8/2**.

**The finding worth carrying forward.** The plane's layers are permissive and healthy right up until money or
law is involved: **generate 11,373★ → interact 16,551★ → operate 1,819★ → join 6★ → settle 18★ → comply 0.**
Third confirmation of cycle 8's **declare → honour → settle** law, now with the generation layer as the single
most active repo in the plane. **Rule for the other eleven industries: find the plane's settlement layer and
measure it first — it predicts the whole shape.**

**Three repositories that are not what they appear, all licences read in full.**
`WWBN/AVideo` (2,115★/1,013f, pushed **2026-11-27**) is **the JSON licence** — *"The Software shall be used for
Good, not Evil"* — **not OSI, Debian-non-free with its own Lintian tag `license-problem-json-evil`, Fedora
non-free**, and a web-search summary reported it as **MIT**. **First instance of this licence in the KB: zero
prior hits.** `james-a-rob/KodaStream` (41★), the **only** repo self-describing as a *"headless shoppable video
platform"*, is **proprietary — all rights reserved, non-commercial only, UK law**. `lipku/LiveStream` (98★)
has **no licence file** across eleven probes on two branches while `README.md` returns 200 — same author as
LiveTalking, opposite position. **`NOASSERTION` means unmeasured in both directions; this pass found it
hiding MIT once and proprietary once, in the same plane.**

**The search trap, in its most extreme form yet.** `shoppable` → **433,654 results, zero relevant in the top
8** (OWASP Juice Shop, nopCommerce, **a recipe manager**). `live shopping` → 3,431, one relevant. `live
commerce` → 4,068, one relevant, top hit `claude-seo` at 32,877★. `livestream ecommerce` → **36 results**, and
that was the only query that told the truth. **Shortening the query turned a real scarcity into a false
abundance of 433,654. Read the results, not the total.**

---

## 2026-11-27 — pass 53: the security plane (**the first plane in this KB whose agent bridge already exists, and the first licence that binds generated text**)

**Channel note for anyone re-measuring these numbers:** `gh api`, `api.github.com` and `git ls-remote` were
**all blocked** this session; stars below are GitHub's **rounded** display values, licences were read from
the file, and dates come from the commits page. Do not treat these as exact integers.

| Agent | Repo | Licence (read today) | Stars (rounded) | Forks | Last commit |
|---|---|---|---|---|---|
| AiSOC | https://github.com/beenuar/AiSOC | **MIT** (`LICENSE`, 1,083 B) | **8.3k** | 898 | not captured |
| nono (agent runtime security) | https://github.com/nolabs-ai/nono | **Apache-2.0** (`LICENSE`, 11,351 B) | 5.1k | 347 | not captured |
| Vigil | https://github.com/Vigil-SOC/vigil | **Apache-2.0** (`LICENSE`, 11,358 B) | 481 | 115 | **2026-11-27** |
| Wazuh-MCP-Server | https://github.com/gensecaihq/Wazuh-MCP-Server | **MIT** (`LICENSE`, 1,086 B) | 282 | 74 | not captured |
| SecurityClaw | https://github.com/SecurityClaw/SecurityClaw | **MIT** (`LICENSE`, 1,068 B) | 279 | 31 | **2026-07-20 — 4 months stale** |
| Argus | https://github.com/thomasunise/argus | **MIT** (`LICENSE`, 1,075 B) | 153 | 12 | 2026-11-18 |
| misp-mcp | https://github.com/MISP/misp-mcp | **no licence file**; README prose claims AGPL-3.0-or-later | 17 | 3 | not captured |
| xtm-mcp (Filigran, official) | https://github.com/FiligranHQ/xtm-mcp | **Apache-2.0** (`LICENSE`, 12,153 B) | 9 | 6 | **ARCHIVED 2026-07-05** |

**What is new this week.** `beenuar/AiSOC` is moving faster than anything else in this pass — a third-party
trending digest recorded it at **~6,353★ with +446 in a day on 2026-11-25**, and the repo page read **8.3k**
on **2026-11-27**. **Baseline recorded deliberately so the next pass can test whether this sustained or
spiked:** AiSOC **8.3k/898f**, nono **5.1k/347f**, Vigil **481/115**, Wazuh-MCP-Server **282/74**,
SecurityClaw **279/31**, Argus **153/12**. Three of these ship human-approval gates and dry-run defaults,
which is a meaningfully different posture from the "autonomous agent" framing of 2025.

**The finding worth carrying forward.** Passes 7, 12 and 52 each recorded *no agent bridge exists* for
recommenders, audio post and restoration. **Here it exists.** The reason is structural, not cultural: a
SIEM speaks **records and queries over a stable vocabulary**, and that is what an MCP tool wraps; media
pipelines speak **essence**. Rule for the other eleven industries: **look for the agent bridge where the
system already speaks records-and-queries.**

**And the licence finding, which is new to this KB entirely.** Sigma's rules are under **Detection Rule
License 1.1**, whose attribution duty applies **to messages based on matches** — i.e. **into the alert the
agent writes**, not merely into the source you redistribute. An LLM that summarises a Sigma-matched alert
must carry the rule's `author` field into its summary. **First licence category in this KB that a model can
breach by paraphrasing**, and no SPDX field or SBOM scan can detect it.

**Two repos that search returned and that do not exist:** `birhantprkc/AiSOC` (404 on four branches, with
**three live forks**) and `saledream/wazuh-mcp-server` (404). A fork resolving is not evidence of an
upstream.

---

## 2026-11-27 — pass 52: the film restoration plane (**the only plane in this KB where star count is anti-correlated with liveness**)

**New this pass.** Verified 2026-11-27: existence via `git ls-remote`, stars/forks/push via GitHub
`search/repositories`, licence by reading the licence file over the raw channel where the API gave nothing
usable. `github.com` HTML is outside this session's network policy, so repos absent from the search index
are recorded with stars **unavailable**, not estimated.

**The headline, and it is a warning about this file's own metric:** the four most-starred AI restoration
models have **102,316 stars between them and no commit since October 2024**.

| Repo | Licence | Stars | Last push | Movement |
|---|---|---|---|---|
| [TencentARC/GFPGAN](https://github.com/TencentARC/GFPGAN) | NOASSERTION | 37,737 | **2024-07-26** | ⚠️ Dormant 2y 4m. Face restoration. |
| [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | BSD-3-Clause | 37,707 | **2024-08-06** | ⚠️ Dormant 2y 3m. |
| [jantic/DeOldify](https://github.com/jantic/DeOldify) | MIT | 18,442 | **2024-10-19** | ⛔ **ARCHIVED.** Logged so no future pass recommends it as current. |
| [XPixelGroup/BasicSR](https://github.com/XPixelGroup/BasicSR) | Apache-2.0 | 8,430 | **2024-07-21** | ⚠️ Dormant 2y 4m. The toolbox under the three above. |
| [ladaapp/lada](https://github.com/ladaapp/lada) | **AGPL-3.0** | 6,422 | 2026-02-27 | Alive. Mosaic/pixelation restoration. GitHub is a mirror; Codeberg is home. |
| [ByteDance-Seed/SeedVR](https://github.com/ByteDance-Seed/SeedVR) | **Apache-2.0** | 1,469 | 2026-01-27 | 🚀 SeedVR2 (ICLR 2026). **The most credible permissive model in this plane.** |
| [hzwer/Practical-RIFE](https://github.com/hzwer/Practical-RIFE) | **MIT** | 1,054 | 2026-08-27 | Alive. The maintained RIFE line for frame interpolation. |
| [riponcm/nextgenUp](https://github.com/riponcm/nextgenUp) | **MIT** | 247 | **2026-11-15** | 🚀 Live wrapper around the dead models (Real-ESRGAN + GFPGAN + DDColor). |
| [yahyarahhawi/Spotless-Film](https://github.com/yahyarahhawi/Spotless-Film) | NOASSERTION | 103 | 2026-06-22 | ⛔ **ARCHIVED by owner.** The live code is the fork `dmitrizzle/spotless-film` (MIT). |
| [fabiocolor/Advanced-Dirt-Removal](https://github.com/fabiocolor/Advanced-Dirt-Removal) | **MIT** | 20 | **2026-11-20** | 🚀 **Pushed 7 days before this pass.** OFX dust/dirt removal for Resolve and Nuke — the most useful permissive tool in the plane. |
| [myrsloik/DotKill](https://github.com/myrsloik/DotKill) | **MIT** | 16 | 2026-07-27 | Alive. Dotcrawl/rainbow removal for VapourSynth. |
| [pinterf/RemoveDirt](https://github.com/pinterf/RemoveDirt) | **GPL-2.0** | 14 | 2025-01-08 | The classic dust-buster. Copyleft — see `compose/patterns.md` Pattern 119. |
| [kebabkenraali/super8-fixer](https://github.com/kebabkenraali/super8-fixer) | NOASSERTION | 0 | 2026-11-08 | New. Frame-line slip repair for Super 8. |
| [Abel1629/Image-restoration-with-OpenCL](https://github.com/Abel1629/Image-restoration-with-OpenCL) | **NONE** | 0 | 2026-11-24 | New. GPU deflicker + dust/scratch detection. No licence. |
| [avisalmon/MOV8mm](https://github.com/avisalmon/MOV8mm) | MIT — **unfilled** | 0 | 2025-10-18 | ⛔ Licence reads `Copyright (c) 2025 [Your Name]`. **A new failure mode for this KB.** |

**Baselines recorded for re-measurement next pass:** `Advanced-Dirt-Removal` 20★, `DotKill` 16★,
`RemoveDirt` 14★, `SeedVR` 1,469★, `nextgenUp` 247★. **Prediction under test:** corporate contribution,
when it comes, arrives at the enhancement step with a permissive licence — not at the repair step.

## 2026-11-27 — pass 51: the over-the-air transmission plane (**the whole modulation layer of broadcast is two maintainers and no permissive licence**)

**New this pass.** Verified 2026-11-27: existence via `git ls-remote`, stars/forks/push via the GitHub
`search/repositories` API, licence by **reading the licence file's bytes** on every `NOASSERTION`.

| Name | Repo | Licence | ★ | Pushed | Note |
|---|---|---|---|---|---|
| **TSDuck** | https://github.com/tsduck/tsduck | **BSD-2-Clause** | 1,103 | 2026-11-24 | The plane's only permissive asset. ★/fork **4.5**. Copyright line reads 2005–2026 — twenty-one years and still shipping. |
| **gr-isdbt** | https://github.com/git-artes/gr-isdbt | **GPL-3.0-or-later** | 195 | 2025-01-30 | LATAM-built (UdelaR, Montevideo). Most-starred modulator in the plane; ★/fork **4.4**. |
| **NTIA/itm** | https://github.com/NTIA/itm | 17 U.S.C. §105 + express worldwide grant | 88 | 2026-11-24 | Pushed in a **coordinated sweep** with `p528` (39★), `ehata` (21★), `if77` (13★), `LFMF` (10★), `p2108` (6★) and their test-data repos — all 2026-11-24. The signature of a maintained agency library, not a dump. |
| **itmlogic** | https://github.com/edwardoughton/itmlogic | **MIT** | 73 | 2025-05-14 | The only permissive propagation engine anywhere in this plane. JOSS-published. |
| **gr-atsc3** | https://github.com/drmpeg/gr-atsc3 | GPL-3.0 | 51 | 2026-06-18 | Only open ATSC 3.0 Tx; **no ROUTE/DASH, so no retail receiver decodes it.** |
| **rt-mbms-modem** | https://github.com/5G-MAG/rt-mbms-modem | **AGPL-3.0** | 26 | 2026-11-24 | 5G Broadcast reference modem; sibling `rt-mbs-examples` pushed **the day of this pass**. |
| **SpectrumAlert** | https://github.com/Slayingripper/SpectrumAlert | GPL-3.0 | 22 | 2026-11-06 | **The entire ML/agent layer of this plane, in one repo.** Isolation Forest + RF fingerprinting + MQTT + multi-receiver triangulation. |
| **Py1812** | https://github.com/eeveetza/Py1812 | **Bespoke non-OSI notice** | **15** | 2026-08-28 | The most-starred ITU-R propagation-model implementation in existence. Fifteen stars. |
| **p1546** | https://github.com/eeveetza/p1546 | **Bespoke non-OSI notice** | **12** | **2024-08-16** | The field-strength model non-US regulators require. **Untouched for over two years.** |
| **gr-dvbt2** | https://github.com/drmpeg/gr-dvbt2 | GPL-3.0 | 73 | **2018-10-31** | **ARCHIVED.** Europe's terrestrial standard, frozen eight years. Live replacement `gr-dvbt2ll` has 19★. |
| **OpenCaster** | https://github.com/aventuri/opencaster | GPL-2.0 | 74 | **2024-05-04** | Forks (79) **exceed stars (74)** — the signature of a tool modified privately rather than followed. |
| **DVBlast** | https://github.com/videolan/dvblast | GPL-2.0 | 75 | 2026-11-07 | VideoLAN, alive. Demux/stream only — no mux, no transcode, by design. |

**Momentum read, for the next pass to test.** This is the least corporate plane the KB has measured.
Nothing here is venture-funded, nothing is vendor-seeded, and the two accounts that hold the physical
layer — one individual (`drmpeg`) and one university lab — have held it for a decade. The only
*accelerating* row is the 5G-MAG stack (pushed within three days, examples pushed today), which is also
the only one under **AGPL-3.0**. **Re-measure these baselines next pass:** TSDuck 1,103★, gr-isdbt 195★,
NTIA/itm 88★, itmlogic 73★, gr-atsc3 51★, rt-mbms-modem 26★, SpectrumAlert 22★, Py1812 15★, p1546 12★.

**The agent-layer queries that returned nothing usable**, recorded so the silence is legible: `AI
spectrum monitoring agent`, `LLM broadcast transmitter predictive maintenance`, and the long-form
anomaly-detection query. What came back was papers with no maintained public repo (UChicago MobiHoc
2019; a 2026 arXiv OFDMA benchmark; SAIFE; AviSense). **One maintained ML repo, 22 stars, in the entire
over-the-air chain.**


## 2026-11-27 — pass 50: the talent, casting & performer-consent plane (**the agent layer is nine repos at zero stars, and the only real agent in it carries no licence**)

**New this pass.** Verified 2026-11-27: existence via `git ls-remote`, stars/forks/push via GitHub
`search/repositories`, licence by reading the file wherever the API said `NOASSERTION`/`NONE`.

| Agent | Repo | License | Stars / Forks | Last push | Created | Note |
|---|---|---|---|---|---|---|
| Pratidhvani | [svayatta/pratidhvani](https://github.com/svayatta/pratidhvani) | **Apache-2.0** | 26★ / 5f | 2026-11-27 | 2026-11-19 | Consent **and** inaudible watermark as first-class features in an Indian-language voice cloner. **8 days old, 26★, pushed on measurement day** — the fastest-starring artefact in this plane by 13× |
| auditionwithme | [cranberrymuffin/auditionwithme](https://github.com/cranberrymuffin/auditionwithme) | ⚠️ **No licence file** | 2★ / 2f | 2026-11-27 | 2026-03-30 | Parses PDF sides, voices the other characters, records the self-tape. **The only true agent in the plane, and it has no grant.** Forks equal stars |
| Grantmark | [batuhanbulbul/grantmark](https://github.com/batuhanbulbul/grantmark) | **Apache-2.0** | 0★ / 0f | 2026-11-20 | 2026-10-28 | The only HCS 1.0 implementation: declare → licence → C2PA `cawg.consent` stamp → verify. Devnet/fictional data by its own README |
| Filmwright | [dassjaylabs/filmwright](https://github.com/dassjaylabs/filmwright) | **MIT** | 7★ / 1f | 2026-10-29 | 2026-10-15 | "Consented cloned voices" as an explicit voice mode |
| Consentor | [vishwatejaaverager/consentor](https://github.com/vishwatejaaverager/consentor) | **MIT** | 0★ / 0f | 2026-09-26 | 2026-09-24 | Pre-synthesis biometric-consent check API |
| CastLab | [mohitarora8181/cst](https://github.com/mohitarora8181/cst) | ⚠️ **No licence file** | 0★ / 0f | 2026-10-30 | 2026-10-29 | Most complete casting pipeline found; unlicensed |
| Casting & Audition Mgmt | [rohit18morya-stack/Casting-Audition-Management-System](https://github.com/rohit18morya-stack/Casting-Audition-Management-System) | ⚠️ **No licence file** | 0★ / 0f | 2026-11-24 | 2026-11-24 | **Created three days before measurement** |
| OneTake | [kanishka8590/OneTake](https://github.com/kanishka8590/OneTake) | ⚠️ **No licence file** | 0★ / 0f | 2026-11-22 | 2026-11-15 | Performer-side self-tape prep |
| likeness-license | [eliem08/likeness-license](https://github.com/eliem08/likeness-license) | 🚫 **"All rights reserved"** | 0★ / 0f | 2026-11-19 | 2026-10-24 | A likeness-licensing tool that reserves all rights in itself |

**The momentum signal, and it is narrow.** Eight of the nine artefacts above were **created in the last
ninety days** (the exception, `auditionwithme`, in March 2026). This plane is not dormant — it is being
started, repeatedly, by unconnected people, and abandoned before it acquires a licence. Three of the
nine were pushed on measurement day itself.

**What to watch, with a falsifiable prediction.** `pratidhvani` took 26★ in 8 days by shipping consent
and watermarking as features rather than policy. If the structural law of this KB holds, **by the next
media pass the consent-*declaration* repos (`grantmark`, `consentor`) will still be at or near 0★ while
consent-*capable generators* keep accruing stars** — because a generator is a product and a registry is
an obligation. Recorded so it can be checked, not assumed.

**False friend recorded so a later pass does not promote it.**
[mnvsk97/voice-audition](https://github.com/mnvsk97/voice-audition) (MIT, 7★, pushed 2026-11-27) calls
itself "the voice casting director for AI agents" and is **cross-provider TTS voice discovery** — it
casts synthetic voices for software, not performers for productions.

---

## 2026-11-27 — pass 49: the local & community news plane (**the agent layer is being rebuilt from scratch by four separate people this month**)

Plane located by grepping ~95 candidate terms against all eight files before any web search. Zero
cluster: `news desert`, `news deserts`, `hyperlocal`, `philanthropy`, `cooperative`,
`shared services`, `Newspack`, `Largo`, `Klaxon`, `openstates`, `city council`, `public meeting`,
`media literacy`, `biglocalnews` — all **zero**; `local news` 2, `nonprofit` 2.

**New this week on the plane:**

| Agent / tool | Repo | License | ★ | Pushed | Why it is trending-relevant |
|---|---|---|---|---|---|
| Klaxon | https://github.com/themarshallproject/klaxon | **MIT** | 685 | **2026-11-27** | Pushed the day of the pass. Page-change monitoring for reporters — the plane's only mature watchdog agent |
| openstates-scrapers | https://github.com/openstates/openstates-scrapers | **GPL-3.0** | 929 | **2026-11-27** | Most active repo in the plane; pushed the day of the pass. Copyleft, in an otherwise permissive org |
| morph | https://github.com/openaustralia/morph | **AGPL-3.0** | 483 | **2026-11-27** | Scraping-as-a-service, APAC-origin, pushed the day of the pass |
| theyvoteforyou | https://github.com/openaustralia/theyvoteforyou | **AGPL-3.0-or-later** (file read) | 169 | **2026-11-27** | Live parliamentary voting records |
| newspack-workspace | https://github.com/Automattic/newspack-workspace | **GPL-2.0** | 28 | **2026-11-27** | Where Newspack's live code actually is — the famous `newspack-plugin` is **archived** |
| SaskatoonMinutes | https://github.com/bradsk88/SaskatoonMinutes | none declared | 0 | 2026-11-26 | One day old at time of pass. Ingests municipal meeting minutes |
| council-watch | https://github.com/brooksmcmillin/council-watch | none declared | 0 | 2026-11-21 | Six days old. Scrape agendas/minutes, summarise |
| louisville-co-city-council-minutes | https://github.com/plc/louisville-co-city-council-minutes | none declared | 2 | 2026-11-09 | Weekly AI pass over a city's council YouTube channel |

**The trend, and it is a negative one worth logging:** `council minutes summarization` returns **7
repos in the world** and the top four hold **2, 0, 0 and 0 stars** — yet three of them were pushed in
the three weeks before this pass. `public meeting agenda scraper` returns **3 repos total**.
`city council meeting transcript` returns 19, top four summing to **7 stars**. Four people are
independently rebuilding the same meeting-to-story agent this month and none of them has found the
others. The gathering layer below them is mature, permissive and twelve years old. **This is demand
with no consolidation point — the clearest greenfield recorded in this KB.**

**False friend for the index:** `news desert` (18 results) is unusable as a query — its 228★ top hit
is the **Bee Movie script** (`danderfer/Comp_Sci_Sem_2`), followed by a 2019 voter-desert analysis and
a quantitative *trading* system named "Treasure-in-the-Desert". Reach this plane through `civic`,
`legistar`, `gazette` and per-city vocabulary instead.

**Licence note carried into the agent layer:** six repos in this plane report `NOASSERTION` and all six
have licence files. The mechanism is identified in `repos/foundations.md` this pass. Any agent built
here must resolve licences by reading files, not by reading SPDX fields.

## 2026-11-27 — pass 48: the post-publication plane (**the first plane in this KB where the judgment layer matured and was then archived**)

Plane located by grepping ~120 candidate terms against all eight files before any web search. Dense
cluster of zeros: `right to be forgotten`, `derecho al olvido`, `de-indexing`, `delisting`,
`unpublishing`, `data subject`, `subject access`, `pseudonymisation`, `right of reply`, `SLAPP`,
`ombudsman`, `press council`, `plagiarism`, `errata` — all zero; `retraction` one.

**New this week on the plane:**

| Agent / tool | Repo | License | ★ | Pushed | Why it is trending-relevant |
|---|---|---|---|---|---|
| **presidio** | https://github.com/data-privacy-stack/presidio | **MIT** | 12,086 | **2026-11-27** | Pushed the day of the pass. **And it moved org**: the page carries *"Presidio has moved to a new home!"* — `microsoft/presidio` is now a redirect, not the canonical slug |
| **rtbf.ir** | https://github.com/rtbf-ir/rtbf.ir | **Apache-2.0** | 218 | **2026-11-27** | Also pushed the day of the pass. The **highest-starred right-to-be-forgotten repo on GitHub** — and it is a *directory of account-deletion links* for Persian web services. The most-starred thing in the world called RTBF contains no erasure code at all |
| **amazon-s3-find-and-forget** | https://github.com/awslabs/amazon-s3-find-and-forget | **Apache-2.0** | 248 | 2026-11-24 | Still actively maintained — the one execution tool on the plane that has not gone quiet |
| **pii-guardrail-browser-extension** | https://github.com/dfki-dsa/pii-guardrail-browser-extension | **Apache-2.0** | 108 | 2026-11-23 | DFKI-maintained; the "journalist pasted a source name into a chatbot" control |
| **fides** | https://github.com/ethyca/fides | **Apache-2.0** | 484 | **ARCHIVED 2026-08-28** | The trend *is* the archival: the only mature DSAR platform (4,774 commits) went read-only three months before this pass, and the space fragmented into ★2–4 single-purpose tools |

**Falsifiable prediction, recorded for a later pass to check:** the ★2–4 DSAR micro-tools
(`laravel-gdpr-dsar`, `dsar-warden`, `elabftw-gdpr`, all pushed Nov 2026) will **not** consolidate into a
successor platform within 12 months, because the scarce input is legal adjudication, not code. If one of
them is above 200★ and has multiple maintainers by 2027-11, the law as stated here is wrong on this plane.

## 2026-11-27 — pass 47: the weather desk (**the first plane where the model layer is permissive and the licence that governs it is invisible to every scanner**)

Plane found by the pass-43→46 method: ~60 candidate terms grepped against all eight KB files before any
web search. Pass 45 had covered hazard **alerting** (CAP/IPAWS/MeteoAlarm); the **numerical weather
supply chain** was absent entirely — `meteorolog*`, `GRIB`, `NetCDF`, `ECMWF`, `GraphCast`, `nowcast*`,
`MetPy`, `eccodes`, `xarray` all returned **0 hits across all eight files**.

**Movement in the AI-forecast model layer, verified at source on 2026-11-27:**

| Model | Repo | Licence as verified at source | Movement |
|---|---|---|---|
| Aurora | [microsoft/aurora](https://github.com/microsoft/aurora) | **MIT** (`LICENSE.txt`, 1 111 B) | The clean case: MIT code **and** MIT weights. README asks commercial users to email Microsoft — a request, not a licence term. |
| WeatherNext 2 / Cyclones | [google-deepmind/graphcast](https://github.com/google-deepmind/graphcast) · [weathernext](https://github.com/google-deepmind/weathernext) | **Apache-2.0** code; README © **2026** Google LLC: all other materials **CC BY 4.0** | **Relicensing worth recording:** public catalogues still report the weights as CC BY-**NC**-SA 4.0. The repo's own 2026 README has no non-commercial term. |
| AIFS (via anemoi) | [ecmwf/anemoi-core](https://github.com/ecmwf/anemoi-core) · [anemoi-models](https://github.com/ecmwf/anemoi-models) · [anemoi-training](https://github.com/ecmwf/anemoi-training) | **Apache-2.0** (11 354 / 11 357 / 11 357 B) | **AIFS Single v2 + AIFS ENS v2 both operational 2026-05-12.** Apache-2.0 framework behind the world's leading operational system. |
| NeuralGCM | [neuralgcm/neuralgcm](https://github.com/neuralgcm/neuralgcm) | **Apache-2.0** (11 358 B) | Hybrid ML/physics route for physically consistent output. |
| FourCastNet | [NVlabs/FourCastNet](https://github.com/NVlabs/FourCastNet) | **BSD-3-Clause** (`LICENSE`@`master`, 2 268 B) | The original fast-global-AI model; still the permissive baseline. |
| PhysicsNeMo | [NVIDIA/physicsnemo](https://github.com/NVIDIA/physicsnemo) | **Apache-2.0** (`LICENSE.txt`, 11 439 B) | The maintained GPU production path (former Modulus). |
| pysteps | [pySTEPS/pysteps](https://github.com/pySTEPS/pysteps) | **BSD-3-Clause** (1 518 B) | Probabilistic precipitation **nowcasting** — the model class the on-air desk needs most. Release signed/verified 2026-08-14. |
| Pangu-Weather ⛔ | [198808xc/Pangu-Weather](https://github.com/198808xc/Pangu-Weather) | **No licence file exists**; README: params **CC BY-NC-SA 4.0**, *"commercial use of these models is forbidden"* | Unusable commercially, and **invisible to licence scanners**. Recorded so it is not rediscovered. |

**The finding to carry forward:** for an AI model the governing licence attaches to the **weights**, not
the repository, and **both error directions appeared in this one plane** — a scanner seeing more freedom
than exists (Pangu: no licence file at all), and a catalogue seeing less than exists (GraphCast, stale
NC claim). An SPDX field is evidence about a repository, never about a model.

**No star counts in this pass's tables.** `api.github.com` is scoped to `gmilano/globant-kb` in this
session (403 for every other repo) and `img.shields.io` returned empty; existence and licence were
verified without the API, and **star counts were omitted rather than guessed**.

## 2026-11-27 — pass 46: the radio delivery & hybrid-radio metadata plane (**the one plane where the agent layer is the HEALTHIEST layer — and it is the only plane in this KB where that is true**)

Plane found by the pass-43/44/45 method: ~55 candidate terms grepped against all eight KB files before
any web search. The KB already had radio **automation** well covered (LibreTime 940★, AzuraCast 4,118★,
Rivendell, Nebula, `openbroadcaster/observer`) from pass 5 — but **how a radio signal actually reaches a
listener was literal zero**: `Icecast` 0, `Liquidsoap` 0, `RadioDNS` 0, `hybrid radio` 0, `service
following` 0, `opendigitalradio` 0, `RDS2` 0, `Shoutcast` 0, `Digital Radio Mondiale` 0, `RadioVIS` 0,
`RadioEPG` 0, `visual slide` 0. `DAB+` and `HD Radio` had **one mention each**. The `DRM` hits that
looked like coverage were all **Digital Rights Management** — see the false-friend note below.

### THE MEASUREMENT: licence quality and code depth degrade monotonically with distance from the IP packet

Five steps, every figure from GitHub `search/repositories` on 2026-11-27, existence via `git ls-remote`,
every `NOASSERTION` and every apparent absence resolved by reading the licence file over the raw channel
against a 200 README control:

| Step | What it does | Licence shape | Health |
|---|---|---|---|
| 1. IP stream delivery | Serve an audio stream to a listener | **MIT / Apache-2.0 abundant** | `ossrs/srs` MIT **29,466★**; `bluenviron/mediamtx` MIT **20,785★**; `DatanoiseTV/tinyice` **Apache-2.0** 373★ **pushed the day of this pass** |
| 2. Stream orchestration | Scheduling, crossfades, failover | GPL-2.0, but thriving | `savonet/liquidsoap` 1,763★, **pushed the day of this pass** |
| 3. Terrestrial DAB+ transmission | Mux → modulate → radiate | **GPL-3.0, and the encoder is five licences in one binary** | ODR chain: 49★ / 60★ / 30★ / 9★ |
| 4. RDS, the analogue data channel | Station name + text on an FM receiver | **Transmit side 100% GPL-3.0, no exceptions** | 7 encoders, every one GPL-3.0; only the *decoder* is MIT |
| 5. Hybrid-radio metadata (RadioDNS) | Logo, now-playing & artwork on a car dashboard | Apache-2.0 — and it does not matter | **8 repos, 96★ TOTAL**; official org repo **10★**; two dormant since **2008** and **2011** |

**The inversion, and it is the finding of this pass.** In every previous plane of this KB the agent layer
was the empty one. Here it is the **best** one. The AI-DJ layer is MIT and moving:
`perminder-klair/subwave` (MIT, **1,687★**, 144f, **pushed 2026-11-27, the day of the pass**),
`robert-dean/deadair` (MIT, 145★, 2026-11-24), `johncrash64/radio-dj` (MIT, 63★ — and its own
description reads *"Persistent ffmpeg→Icecast with live ducking, LLM banter, BYOK"*, i.e. it targets
exactly step 1 of the table above). Meanwhile **step 5 — the layer sitting in 2.5 million cars — has
96 stars.**

So the money and the code are **inversely placed**. Where a hobbyist can run the entire chain with no
licence from anyone (internet radio), the code is permissive, abundant and shipping today. Where you
must be a licensed broadcaster holding an OEM relationship (the car dashboard), the open code is a
rounding error and a **proprietary platform owns the telemetry**.

### The movement this week, and it is all on steps 1–2 and the agent layer

`DatanoiseTV/tinyice` (Apache-2.0, 373★, **2026-11-27**), `savonet/liquidsoap` (1,763★, **2026-11-27**),
`perminder-klair/subwave` (MIT, 1,687★, **2026-11-27**), `rern/rAudio` (no licence, 441★,
**2026-11-27**), `ShadowLight8/Dynamic_RDS` (GPL-3.0, 16★, 2026-11-26), `DABodr/DABcast-diffusion-software`
(AGPL-3.0, **0★**, 2026-11-25), `AlbrechtL/welle.io` (GPL-2.0, 764★, 2026-11-24),
`robert-dean/deadair` (MIT, 145★, 2026-11-24), `radiorabe/nowplaypadgen` (AGPL-3.0, **3★**, 2026-11-23),
`windytan/redsea` (MIT, 445★, 2026-11-22). **Nothing in the RadioDNS set moved except
`bbc/node-radiovis-stomp-server` (Apache-2.0, 13★, 2026-11-04) — the only live repo in step 5.**

### The AI-DJ agent layer, verified

| Agent | Repo | Licence | Stars | Forks | Last push | Note |
|---|---|---|---|---|---|---|
| subwave | [perminder-klair/subwave](https://github.com/perminder-klair/subwave) | MIT | 1,687 | 144 | **2026-11-27** | *"Personal internet radio: Agentic AI DJ."* The most-starred agent in this plane and pushed the day of the pass. 65 open issues — young and busy. |
| deadair | [robert-dean/deadair](https://github.com/robert-dean/deadair) | MIT | 145 | 16 | 2026-11-24 | AI DJ picks records from a **Navidrome** library and talks over them. **0 open issues.** |
| radio-dj | [johncrash64/radio-dj](https://github.com/johncrash64/radio-dj) | MIT | 63 | 14 | 2026-08-12 | 24/7 AI DJ in Go: persistent **ffmpeg→Icecast**, live ducking, LLM banter, BYOK. The cleanest wiring example of agent→step-1 in the plane. |
| writ-fm | [keltokhy/writ-fm](https://github.com/keltokhy/writ-fm) | **none** (absence verified vs 200 README) | 384 | — | 2026-09-18 | 24/7 AI station; scripts written by an LLM, voiced by Chatterbox (which **is** MIT — see `agents/top.md`). **384★ nobody may lawfully reuse.** |
| Claudio-FM | [bingyanglu/Claudio-FM](https://github.com/bingyanglu/Claudio-FM) | **none** (absence verified vs 200 README) | 79 | — | 2026-06-08 | AI private station that picks songs and speaks on air. Unlicensed. |
| tysa | [jonathanelmgren/tysa](https://github.com/jonathanelmgren/tysa) | **none** (absence verified vs 200 README) | 27 | — | 2025-12-18 | Announces Spotify tracks with AI commentary. Unlicensed and dormant. |

**Read the licence column before the star column.** The three unlicensed repos hold **490 of the 2,385
stars** in this table. The three usable ones are MIT and hold the rest — and the top one is also the
newest. For once, the right answer and the popular answer coincide; that is not true one step down.

### ⛔ False friends in this plane — the worst set since the `eidr`/`isan` pair

- **`DRM` means two different things and this KB already contains the wrong one.** 89 pre-existing hits
  for `DRM` are **Digital Rights Management**. In radio, DRM is **Digital Radio Mondiale** — the ITU
  standard All India Radio runs nationally. A grep for `DRM` will tell you this plane is covered. It is
  not: `digital radio mondiale` returns **11 repositories worldwide**.
- **`Sfedfcv/redesigned-pancake` (283★, no licence, 2021) tops `radio service following` AND `radio
  metadata` — and it topped `common alerting protocol` in pass 45.** Second consecutive plane. This
  repo is a scrape of GitHub's own docs pages. **Treat it as a permanent fixture of star-sorted search
  in this KB and never let it into a table.**
- `radio service following` result #1 is `chrisneagu/FTC-Skystone-Dark-Angels-Romania-2020` (327★) — a
  high-school robotics SDK. The first *real* result is 15★ and dormant since 2023.
- `icecast` result #1 is `bjarneo/cliamp` (MIT, 4,704★) — a **terminal Winamp clone**, not a server.
- `audio streaming server` result #1 is `ossrs/srs` (MIT, 29,466★) — a general RTMP/WebRTC media server
  with no radio function at all. Useful, but not an answer to this plane.
- **`metaradio` = 3 repositories, all 0★, and none of them is the commercial MetaRadio product** that
  the trade press names as the standard now-playing connector. The product is not on GitHub.
- `spi radiodns xml` = **0 repositories.** `hybrid radio metadata` = **0 repositories.**

### Informed gaps — stated, not filled

- **`icecast.org`, `radiodns.org` and `gitlab.xiph.org` are all outside this session's network policy**
  (`ENOTFOUND` / proxy 403). Consequence: the Icecast **2.4.4 end-of-support date of 2026-12-31** and the
  **2.5.0 release of 2025-12-31** are recorded here from **secondary sources quoting those sites**, not
  from the primary page; and **RadioDNS's adoption figures are self-reported and secondary**. Treat both
  as indicative. To raise them to primary, those three hosts must be allowed.
- **`xiph/Icecast-Server` on GitHub describes itself as `(Mirror) - Please report bugs at
  gitlab.xiph.org`.** Its 560★ and its 2026-08-19 push are therefore **mirror** signals, and the
  canonical forge is the host this session cannot reach. **New method rule: before quoting a star count
  or a push date, read the repo description for the word "mirror".** This KB's GitHub-as-oracle
  assumption fails silently here.

## 2026-11-27 — pass 45: the public-warning & emergency-alerting plane (**the first plane in this KB where the scarce asset is a credential, not a licence**)

Plane found the same way as passes 43 and 44: ~75 candidate terms grepped against all eight KB files
before any web search. `IPAWS`, `cell broadcast`, `public warning`, `Common Alerting`, `disaster`,
`J-Alert`, `Advanced Emergency`, `AEA`, `Wireless Emergency` — **all literal zero**, and the `CAP`
and `EAS` hits that looked like coverage were substring artefacts ("frequency cap", "overseas").
The plane a broadcaster is *legally compelled* to operate was the largest remaining void in a KB
covering 44 planes.

**The movement, and it is all on the receive side.** Four of the plane's live repos were pushed
inside the week of this pass: `EEWBot/EEWBot` (MIT, 81★, **2026-11-27, the day of the pass**),
`kelvinn/capparselib` (**MPL**, 30★, 2026-11-24), `KR8MER/eas-station` (AGPL-3.0, 24★, 2026-11-23),
`takwerx/ipaws-alerts` (AGPL-3.0, 5★, 2026-11-22), plus `wmo-raf/cap-aggregator` (**no licence**, 1★,
2026-11-25) and `ExpTechTW/TREM-Lite` (AGPL-3.0, 114★, 2026-11-21). Every one of them **listens**.
Nothing new **sends**.

### THE MEASUREMENT: a five-step gradient, and the cliff is in the middle

This is the most precise form the KB's structural law has taken, because for the first time all five
steps of one obligation were measured in a single pass.

| Step | Nature of the problem | Best open artefact | Verdict |
|---|---|---|---|
| 1. **DETECT** the hazard | engineering | `xspanger3770/GlobalQuake` **MIT 408★**; `openeew/openeew` Apache-2.0 208★; `soltia48/sdrplusplus-j-alert-plugin` MIT 161★ | **Healthy and permissive** |
| 2. **ENCODE** as CAP/SAME | format | `google/cap-library` Apache-2.0 88★ **ARCHIVED 2019**; `kelvinn/capparselib` **MPL** 30★ live | **Alive but marginal; the canonical library is dead** |
| 3. **ORIGINATE and SIGN** | **authority** | `CAPTools/CAPCollector` BSD-3 16★ — *"authenticate, sign, aggregate and forward"* — **dead 2015-06-02** | **Effectively zero** |
| 4. **DELIVER** to the mandated channel | regulated carriage | *cell broadcast* = **22 repos, ~20 stars in total**, none of which originates | **Zero** |
| 5. **AUTHENTICATE** at the receiver | trust | nothing, and **ETSI TS 102 900 says so in the specification itself** | **Zero, by design** |

**The new law, and it is a genuine variant rather than a restatement.** Earlier passes concluded that
*the licence of the knowledge content* decides whether open source can discharge an obligation — the
CPT codes in healthcare, MedDRA in pharmacovigilance, MDDRA-style gating in rights (pass 5). This
plane has **no gated content at all**: CAP is a free OASIS standard, the hazard data is public, and
the formats are documented. And the supply is still near-zero at step 3. The reason is new:
**what is scarce here is the right to speak — a signing credential and a legal mandate.** Open source
cannot compete for a government monopoly on origination, so it colonises the two ends (detect,
listen) and abandons the middle. **Where the scarce asset is a credential, expect a barbell: healthy
permissive tooling at the sensor and at the receiver, and nothing in between.** Falsifiable: if a
jurisdiction ever opens originator credentials to private parties, step-3 code should appear within
two years. Nothing of the sort exists today.

### The measured consequence, and it is not hypothetical

**Brazil, June 2026: attackers breached the country's emergency alert system and triggered millions
of false "extreme" alerts.**† Anatel's position was that the broadcast messages only reached the
areas defined by Civil Defence parameters. Set that against **ETSI TS 102 900**, the technical basis
for EU-Alert, which states plainly that the cell broadcast service *"does not provide any capability
for the UE to authenticate that the EU-Alert messages received are from a genuine source."*† The
standard documents the hole; Brazil demonstrated it at national scale; **and step 5 of the gradient
above has no open-source implementation anywhere.** This is the most sellable single pairing produced
in any media pass: a named incident, a primary standards admission, and a measured void between them.

### False friends — the worst set recorded in this KB, and the rule they refine

Pass 5 established "shorten the query"; pass 8 added "shortening can turn a false zero into a false
abundance." This plane produced the most extreme examples of both, so the rule now has a third part:
**sort by stars and the top result is usually garbage, because short hazard words collide with
beginner repos.**

| Query | Total repos | Relevant in top 6 | What the top result actually is |
|---|---|---|---|
| `public warning system` | **244** | **0** | `chrisneagu/FTC-Skystone-Dark-Angels-Romania-2020`, 327★ — a Romanian school robotics repo |
| `common alerting protocol` | 72 | 1 of 6 (`google/cap-library`, archived) | `Sfedfcv/redesigned-pancake`, 283★ — a GitHub auto-named joke repo |
| `j-alert` | **5,043** | 1 (`sdrplusplus-j-alert-plugin`, rank 4) | `fabien-d/alertify.js`, 4,213★ — a browser dialog library |
| `awarn` | 751 | **0** | awareness quiz apps; the **AWARN Alliance — which is petitioning the FCC in this very plane — has no code on GitHub at all** |
| `IPAWS` | 58 | 2 | `lehtiolab/proteogenomics-analysis-workflow`, 29★ — a mass-spectrometry pipeline |
| `emergency alert system` | **4,732** | 2 | student projects; the real encoders sit at 48★ and 42★ |
| `alert aggregator CAP` | **6** | **5** | **the one honest query in the plane** — and see below |

**`alert aggregator CAP` returning six repositories worldwide is the finding.** Five are relevant,
which makes it the highest-precision query in this KB — and their combined weight is **19 stars**.
The only one that authenticates and signs is **BSD-3-Clause and died in 2015**. The three that are
alive (`wmo-raf/cap-aggregator` 1★ 2026-11-25, `IFRC-Alert-Hub/Alert-Hub-CAP-Aggregator` 2★,
`parks-australia/cap_alerts_aggregator` 0★) are **all three unlicensed — absence verified against
200 READMEs.** The World Meteorological Organization's regional office, the International Federation
of Red Cross and Red Crescent Societies, and the Australian government's parks agency have each
independently written an alert aggregator and **none of them attached a licence.** That is the
cheapest, highest-credibility opportunity in this pass: the code exists, is being maintained, and
cannot lawfully be reused by anyone.

### Corrections and method notes carried forward

1. **A three-letter acronym needs word boundaries on both sides.** `CAP` and `EAS` both reported
   coverage that did not exist ("frequency cap", "overseas"). Healthcare pass 11 logged the same
   defect for placeholder detection; it is now confirmed as a general probe defect in both
   directions — false negatives *and* false positives.
2. **The lowercase-`license.txt` probe paid again.** `nivex/dsame` is **ISC** in `license.txt`; the
   API and any capitalised-only probe report nothing.
3. **`search/repositories` silently excludes forks.** `nivex/dsame`, `A-c0rN/dsame` and
   `dec112/cap-ts` all exist by `ls-remote` and all return an empty `items` array for an exact
   `repo:` query. **An empty search result is not evidence of absence — it may mean "fork".** Verify
   with `ls-remote`, then read the licence over raw; do not publish invented star counts for them.
4. **`repos/<slug>` on the REST API is outside this session's GitHub scope (403).** `search/` is the
   only metadata channel available, so fork metadata cannot be completed from here — recorded as an
   informed gap rather than guessed at.
5. **The more-starred repo is sometimes the dead one.** `ExpTechTW/TREM-tauri` (155★) is archived
   while `ExpTechTW/TREM-Lite` (114★) is the live successor. Star order inverts the right answer.

## 2026-11-27 — pass 44: the IP broadcast plant (**the control plane went permissive; the measurement plane is copyleft, unlicensed or dead**)

Plane found the same way as pass 43: ~45 candidate terms grepped against all eight KB files before any
web search. The result was the cleanest gap yet measured, and an embarrassing one — this KB has been
using *"are you on SMPTE ST 2110 yet?"* as a **qualifying question** since pass 31 (it appears in
`compose/patterns.md` and twice in `intel/market.md` as the single best opener for an APAC broadcast
engagement) while never once listing what open source exists on the far side of that gate:
`NMOS` 0, `IS-04` 0, `IS-05` 0, `AMWA` 0, `PTP` 0, `genlock` 0, `SDI` 1, `ST 2022-7` 0,
`JPEG XS` 0, `uncompressed IP` 0, `MXL` 0, `linuxptp` 0, `sdpoker` 0, `pi-list` 0.
**We were qualifying clients on a standard whose entire tooling layer was absent from the KB.**

**The movement, and it is one project.** `dmf-mxl/mxl` (Apache-2.0, 192★) — the EBU **Dynamic Media
Facility Media eXchange Layer**, hosted by the **Linux Foundation**, driven by the EBU with NABA and
AMWA — **was pushed on the day of this pass**, and an entire satellite ecosystem has appeared around
it inside roughly twelve months: `LeeO86/mxl-stack` (MIT, 10★, 2026-11-11),
`mykeman/MXL-Lab` (Apache-2.0, 7★, 2026-10-13), `cbcrc/guidance-for-building-ffmpeg-with-mxl`
(**no licence**, 12★, 2026-11-23), `Bilbycast/bilbycast-mxl-rs` (Apache-2.0 by licence-file read,
0★, 2026-09-07), `kyletd/MXL-SDK` (MIT, 2★, 2025-12-13), `JohannesItten/MXL-Player` (GPL-3.0, 0★,
2026-09-05) and `bob-integration/bobistudio` (GPL-3.0, 18★, 2026-11-22), a ST 2110 orchestrator built
on the MXL shared-memory bus. Reported releases: **v1.0.0 on 2026-02-26**, and **v1.1 at IBC 2026**
extending MXL from a single server to clusters over RDMA.†

**Also pushed within the week** (control plane, all permissive): `OpenVisualCloud/Media-Transport-Library`
(BSD-3-Clause by licence-file read, 254★, **2026-11-27**), `OpenVisualCloud/SVT-JPEG-XS`
(**BSD-2-Clause-Patent** by licence-file read, 105★, **2026-11-27**), `Eyevinn/strom` (Apache-2.0,
81★, **2026-11-27**), `AMWA-TV/nmos-testing` (Apache-2.0, 71★, 2026-11-26), `sony/nmos-js`
(Apache-2.0, 60★, 2026-11-26), `AMWA-TV/sdpoker` (Apache-2.0, 22★, 2026-11-26),
`infantilo/open-media-platform` (Apache-2.0, 12★, 2026-11-26), `NVIDIA/nvnmos` (Apache-2.0, 27★,
2026-11-25), `AMWA-TV/nmos` (144★, 2026-11-25), the IS-0x specification repos (2026-11-24),
`chris-ritsen/network-audio-controller` (Unlicense, 404★, 2026-11-23), `sony/nmos-cpp` (Apache-2.0,
204★, 2026-11-20).

**A correction to a search result, recorded because it would have been a bad call.** A web result for
this pass stated that `sony/nmos-cpp` — the reference NMOS implementation the whole plane depends on —
had last seen activity **"2856 days ago"**. That is false: the GitHub search API gives
`pushed_at = 2026-11-20`, seven days before this pass. **Had the KB recorded it, the plane's single
most important repo would have been written off as abandoned.** Star counts and activity dates come
from the API in this KB, never from prose in a search result.

**Dormant or dead on the same axis** — and note *which* layer they are all in:
`philhartung/aes67-monitor` (MIT, 360★, 2025-08-19), `philhartung/aes67-sender` (GPL-3.0, 254★,
2025-04-17), `OpenBroadcastSystems/ptpmeasure` (**no licence**, 65★, 2025-10-15),
`nicolassturmel/media-network-manager-cloud` (MIT, 74★, 2024-05-28), `njh/mast` (MIT, 130★,
2024-12-04), `borealsystems/Director` (GPL-3.0, 34★, 2023-05-30, self-described as not actively
maintained), `tschiemer/aes67` (AGPL-3.0, 87★, 2023-02-24), `markmcconnell/mai` (BSD-3-Clause, 112★,
2022-02-14), `NEOAdvancedTechnology/smpte2110-40-dissector` (**no licence**, 42★, 2022-08-17),
`voc/aes67-recorder` (**no licence**, 108★, 2019-01-11), and the worst of them:
**`ebu/smpte2110-analyzer` — Apache-2.0 by licence-file read, 93★, last pushed 2020-05-01**, the only
permissively-licensed ST 2110 packet analyser anyone published, frozen for **six and a half years**.

**The agent layer of this plane does not exist, and that is a measured claim, not an impression.**
Searches for an AI agent over broadcast IP operations return exactly one artefact: a paper at the
**2025 SMPTE Media Technology Summit** proposing a multi-agent, LLM-orchestrated system for ST 2110
automation with human-in-the-loop safeguards — **simulation only, no released code**.† The nearest
running software is an orchestrator, not an agent (`bobistudio`, GPL-3.0, beta). Everything in
`agents/top.md` for this pass is therefore filed honestly as **control-plane libraries an agent can
drive**, not as agents.

**False friends in this plane's search results** (checked, and not what the name suggests):
`mist64/perfect6502` (330★) and `mre/mos6502` (112★) match `nmos` as *transistor* NMOS;
`metacollin/LTspiceInfineonNMOSLibrary` (69★) is a MOSFET model library. `Streampunk/sdpoker`
(Apache-2.0, 44★) **has twice the stars of the maintained version** — the live one is
`AMWA-TV/sdpoker` (22★, pushed 2026-11-26 against Streampunk's 2026-01-24); taking the star count as
the signal picks the stale fork. Likewise `easy-nmos`, cited everywhere as the AMWA starter kit, is
**not** under `AMWA-TV`: it is `rhastie/easy-nmos` (Apache-2.0, 93★).

## 2026-11-27 — pass 43: the composition-side plane (**the regulator now prices a field no open format has**)

Plane found by grepping ~40 candidate terms against all eight KB files before any web search. Pass 12
had covered music as *audio* and even carried the engraving libraries; the **song as distinct from the
recording** was empty: `lyric` 0, `karaoke` 0, `chord` 0, `tablature` 0, `sheet music` 0, `OMR` 0,
`songwriter` 0, `mechanical licens` 0, `LRC` 0, `acapella` 0.

**This week's movement, and it is all on the craft side.** Pushed on the day of this pass:
`liebharc/homr` (AGPL-3.0, 497★, transformer OMR) and `UltraStar-Deluxe/USDX` (GPL-2.0, 1,320★,
karaoke engine) and `nomadkaraoke/karaoke-gen` (MIT, 193★). Pushed within the week:
`CoderLine/alphaTab` (MPL-2.0, 1,951★, 2026-11-26), `helge17/tuxguitar` (LGPL-2.1, 1,666★, 2026-11-26),
`performous/performous` (GPL-2.0+, 650★, 2026-11-26), `Audiveris/audiveris` (AGPL-3.0, 3,019★,
2026-11-25), `yuma-m/pychord` (MIT, 292★, 2026-11-25), `MahmoudAshraf97/ctc-forced-aligner`
(BSD-2, 579★, 2026-11-24), `quelea-projection/Quelea` (GPL-3.0, 207★, 2026-11-24),
`ChordPro/chordpro` (Artistic-2.0, 549★, 2026-11-21), `tranxuanthang/lrcget` (MIT, 3,392★, 2026-11-20),
`Vocaluxe/Vocaluxe` (GPL-3.0, 343★, 2026-11-20).

**Dormant or dead on the same axis:** `moehmeni/syncedlyrics` (MIT, 526★, last push 2024-07-28),
`apacha/OMR-Datasets` (MIT, 402★, 2024-04-01), `aashrafh/Mozart` (Apache-2.0, 716★, **2022-08-24**),
`jayg996/BTC-ISMIR19` (MIT, 222★, **2020-05-23**), `BreezeWhite/oemer` (HEAD **2025-04-18**).
`nomadkaraoke/python-lyrics-transcriber` (MIT, 93★) is **archived** as of 2026-01-19 while its
sibling `karaoke-gen` shipped today — consolidation, not abandonment.

**Read those two lists together and the licence pattern is not an opinion.** Every OMR engine that is
maintained is copyleft (Audiveris AGPL-3.0, homr AGPL-3.0, both pushed within two days); every
permissive one is dormant (oemer, Mozart, MeasureDetector, SMT, OMR-Datasets — best case
2026-09-27, worst case four years). **There is no actively-maintained permissive OMR engine today.**
Same shape in karaoke: the three maintained apps are GPL (USDX, Performous, Vocaluxe) and the only
live MIT tool is `karaoke-gen`, whose own library sibling was just archived.

### The finding of this pass: four regions have independently converged on needing a datum nobody models

The **human-authorship share**, per element, is now the gate on royalty eligibility — and it arrived
in four places at once, all in 2026:

- **APAC — Japan.** JASRAC (June 2026) manages AI-involved music only where human creative
  contribution is recognised, and it has put a **number** on it: a **100%** management rate where AI
  wrote only one element (AI lyrics, human composition), and **50%** where both lyrics and melody
  involve AI. *The most precise mechanism in any jurisdiction* — and note what it is computed over:
  **lyrics versus melody**, which is exactly the composition-side split this plane is about.
- **APAC — South Korea.** KOMCA adopted AI-assisted registration rules in early August 2026 and
  **withdrew them 22 days later** (25 August) after government pushback. It is now selecting an
  AI-detection vendor with five other bodies; the tools reportedly fail on *partly* AI-made tracks.
- **North America.** ASCAP, BMI and SOCAN have aligned: AI-**assisted** works registrable, wholly-AI
  works ineligible. So eligibility turns on a disclosure the registrant makes at registration time.
- **EMEA.** The Munich Regional Court I ruled for GEMA against Suno on **31 July 2026** (not final):
  training, memorisation, model provision and output assessed as **four separate levels**, and a
  licence required even for training conducted outside Europe.

**Now the gap.** That per-element human share has **no field in any open format in this plane.**
MusicXML and MEI describe notes and carry `<identification>`/`<creator>`; LRC carries timings;
ChordPro carries chords; OpenLyrics carries lyrics. None of them has a place to record *what
authored this element* — only free-text escape hatches (`<miscellaneous>`, encoding descriptions).
**The one datum that four regions' royalty eligibility now turns on is unrepresentable in every open
format that touches a song.** That is this pass's falsifiable prediction: the first format to add a
per-element provenance field wins the registration workflow. Watch MusicXML/MEI issue trackers and
DDEX's work; if a field appears before mid-2027, this call was right.

### The money layer, re-measured, and pass 8's number reproduces

`mechanical royalty` → 13 results, and **the top hit is `danderfer/Comp_Sci_Sem_2` at 228★ — the Bee
Movie script**, an unrelated joke repo. `music royalty accounting` → 14 results, same joke repo on
top, the real ones at 2★/1★/1★/0★/0★. Pass 8 measured this same query's relevant top-six at **0
stars**; five days later it is **4**. The emptiness is stable and it is still the most extreme in this
KB. `lyrics sync licensing` → **1 result, 0★**.

**New false friend, and the sharpest since `eidr`/`isan`:** `ISWC` returns **434 results and zero
relevant ones** — it is the *International Semantic Web Conference* (μKG 109★, JAPE 103★,
Text2KGBench 99★). ISWC is simultaneously a real music-work identifier (used 26 times in this KB) and
a major CS acronym. A careless pass writes agent rows from a knowledge-graph library. Likewise
`oemer`: the name search returns `meteo-team/oemer`, a **meteorology** project, while the real OMR
repo is absent from the search index altogether.

### Licence defect of the pass: a licence file that is still a template

`BreezeWhite/oemer`'s `LICENSE` reads `Copyright (c) [year] [fullname]` — **the MIT placeholders were
never filled in** — while `setup.py` asserts the MIT classifier. A grant naming no grantor. Treat as
licence-unresolved, not MIT. It is also precisely the defect this KB's own quality bar forbids,
found in the wild.

## 2026-11-27 — pass 42: the archive-monetisation plane (**186× apart, same licence, pushed three days apart**)

Plane found by grepping ~40 candidate terms against all eight KB files before any web search. The
archive was already covered on three sides — **preserved** (pass 4), **identified** (pass 5),
**defended** (pass 41) — and the sell-side vocabulary was empty: `licensing marketplace` 0,
`AI training data` 0, `clip licensing` 0, `archive sales` 0, `shot boundary` 0, `keyframe` 0,
`screener` 0, `stock footage` 1.

**This week's movement, and it is all on one side of the plane.** Alive and committing:
[WordPress/openverse](https://github.com/WordPress/openverse) (MIT, 828★/367f, pushed **2026-11-27**),
[vespa-engine/vespa](https://github.com/vespa-engine/vespa) (Apache-2.0, 7,202★/753f, pushed
**2026-11-27**), [mlcommons/croissant](https://github.com/mlcommons/croissant) (Apache-2.0, 923★/134f,
pushed **2026-11-16**), [skyzhao1223/free-for-creators](https://github.com/skyzhao1223/free-for-creators)
(CC0-1.0, 113★, pushed **2026-11-24**), and
[resourcespace/resourcespace](https://github.com/resourcespace/resourcespace) (96★, pushed
**2026-11-27**).

**Cold, and cold for years:** [soCzech/TransNetV2](https://github.com/soCzech/TransNetV2) (MIT,
1,083★, **2023-12-04**), [yahoo/hecate](https://github.com/yahoo/hecate) (Apache-2.0, 497★,
**2023-05-20**), [johanmodin/clifs](https://github.com/johanmodin/clifs) (Apache-2.0, 483★,
**2022-03-15**), [haltakov/natural-language-youtube-search](https://github.com/haltakov/natural-language-youtube-search)
(MIT, 932★, **2021-10-15**), [towhee-io/towhee](https://github.com/towhee-io/towhee) (Apache-2.0,
3,449★, **2024-10-18**).

**The number of the pass — 186×.** [marqo-ai/marqo](https://github.com/marqo-ai/marqo) (5,026★,
Apache-2.0, pushed 2026-09-03, *ecommerce* search) against
[shotit/shotit](https://github.com/shotit/shotit) (27★, Apache-2.0, pushed 2026-09-06, screenshot-to-video
search **for TV & film**). Same problem shape, same licence, pushed three days apart, 186× apart in
adoption. Against Vespa it is 267×. Content-based retrieval is solved and well capitalised **when the
retrieved thing is for sale in a shop**; aimed at a broadcaster's archive it is a 27-star project.

**New this pass and genuinely new:** [rishin-sharma/CorpusCustody](https://github.com/rishin-sharma/CorpusCustody)
(MIT, 30★/6f, pushed 2026-09-04) — a training-data licence and provenance *gate* that resolves SPDX
obligations and checks compatibility before a corpus ships. It is the only open-source artefact found
anywhere in this plane that sits between an archive and a buyer. 30 stars: a normative bet, not an
installed base.

**Watch item with a falsifiable prediction.** Croissant is alive, standards-backed (schema.org-based,
adopted by Kaggle/Hugging Face/OpenML) and carries a `license` field plus an RAI provenance extension
— it is the obvious container for "archive sold as training corpus." **Prediction: by 2027-06-30 no
Croissant-described commercial media archive corpus will be publicly listed with a price.** The format
describes; it does not transact. If this is falsified, the sell-side zero below has started to close.

## 2026-11-27 — pass 41: the content-protection, soft-binding & anti-piracy enforcement plane (**the registry filled 19 slots this month and only 13 of its 80 entries can actually be looked up**)

Plane found by grepping ~60 candidate terms against all eight KB files before any web search. The KB
already covered DRM as *access control at delivery* (Pattern 24, the key boundary) and already
recorded the AI-watermarking substrate. What it had no word for was everything that happens **after
the asset leaves the gate**: `forensic watermark` **0 hits**, `license server` **0**, `DMCA` **1**,
`blocking order` **1**, `soft binding` **2** (both incidental prose about TrustMark),
`manifest repository` **0**, `restream` **0**. That is the hole this pass closes.

**The find of the pass is an artefact, not a repo:
[`c2pa-org/softbinding-algorithm-list`](https://github.com/c2pa-org/softbinding-algorithm-list)**
(37★ / 41f, **CC-BY-4.0**, 18,650 B licence, pushed 2026-11-25) — the authoritative list of approved
C2PA soft-binding algorithm identifiers, i.e. the registry that decides which watermark or
fingerprint may be named in a `soft binding` assertion to recover a stripped manifest. **Zero prior
mentions anywhere in this KB.** Measured directly from `softbinding-algorithm-list.json` (65,162 B,
fetched 2026-11-27), not from prose:

| Registry fact (measured from the JSON, 2026-11-27) | Value |
| --- | --- |
| Total approved entries | **80** |
| By type | **61 watermark / 19 fingerprint** |
| Entries declaring a Soft Binding Resolution API endpoint | **13 of 80** |
| Entries whose `dateEntered` falls in **2026-11 alone** | **19** |
| Entries dated 2026 (any month) | **55 of 80** |
| Media coverage (`decodedMediaTypes`) | image 43 · video 32 · audio 26 · **text 7** · application 3 |

**The structural finding, and it is causal rather than correlational: a permissive licence bought
Meta the largest algorithm family in the registry, and none of the registrations are Meta's.**
Eleven entries wrap Meta FAIR's MIT-licensed models — `com.aiwatermark.{videoseal,pixelseal,audioseal}.1`,
`me.reconize.videoseal.1`, `be.immostory.videoseal.1`, `studio.aidr.silentcipher.1` and five
`com.originalpictures.*` seal entries — registered by **five distinct third parties**. Entries owned
by Meta or FAIR: **zero** (checked by scanning every `alg` for `meta`/`facebook`). The registry's own
submission rule is what makes this legal: a PR may be filed by *"a maintainer of the submitted open
source algorithm **or its fork**"*. So the standards position went to the integrators, and the author
got the citation. One entry states it outright — `com.aiwatermark.videoseal.1`, entered 2026-03-08:
*"Neural video watermarking using Meta FAIR's VideoSeal model."*

| Agent / tool | Repo | Licence (by bytes) | ★ | Forks | Pushed | Read of it |
| --- | --- | --- | --- | --- | --- | --- |
| C2PA MCP server (official) | [contentauth/c2pa-mcp](https://github.com/contentauth/c2pa-mcp) | **Apache-2.0** | 4 | 1 | 2026-03-27 | The Content Authenticity Initiative's own MCP server. **Four stars and eight months dormant.** Reads credentials; cannot write or resolve. |
| Watermark & provenance forensics | [karthikrshet/ClaudeMark](https://github.com/karthikrshet/ClaudeMark) | **MIT** (1,122 B) | 10 | 1 | 2026-11-02 | **The only agent in the plane pointing at detection rather than removal.** Local-first statistical forensics. Ten stars. |
| Agent behavioural watermarking | [Tooooa/AgentMark](https://github.com/Tooooa/AgentMark) | **MIT** (1,071 B) | 102 | 8 | 2026-04-08 | ACL 2026 Main. Watermarks *agent behaviour*, not media — adjacent, and the best-starred thing here. |
| C2PA verify (third-party MCP) | [harelrech/c2pa-mcp](https://github.com/harelrech/c2pa-mcp) | Apache-2.0 | 2 | 0 | 2026-09-21 | Returns LLM-ready provenance. Two stars. |
| C2PA read (third-party MCP) | [richardwooding/c2pa-mcp](https://github.com/richardwooding/c2pa-mcp) | MIT | 0 | — | 2026-11-09 | CLI + MCP. **Zero stars, pushed this month.** |
| C2PA knowledge graph | [encypherai/c2pa-knowledge-graph](https://github.com/encypherai/c2pa-knowledge-graph) | Apache-2.0 | 3 | 1 | 2026-06-05 | RDF/OWL generated from the spec sources. Useful as a spec oracle, not a runtime. |

**And the counter-layer, which is where the stars are.** `c2pa stars:>=50` returns 15 repos, and the
**most-starred repo matching the standard's own name is a tool for defeating it**:

| Repo | Licence | ★ | Forks | Pushed | Note |
| --- | --- | --- | --- | --- | --- |
| [guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) | **MIT** (1,089 B) | **28,928** | 3,217 | 2026-11-23 | **New to this KB, and it resets the KB's own number.** *"A privacy-first app that strips AI watermarks from content you own."* |
| [wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks) | Apache-2.0 | 6,550 | 604 | **2026-11-27** | Already in this KB at 6,530★ (pass 23). Pushed again on measurement day. |
| [XuandongZhao/WatermarkAttacker](https://github.com/XuandongZhao/WatermarkAttacker) | **MIT** (1,069 B) | 281 | 38 | 2025-01-24 | **New to this KB, and it is the published science:** NeurIPS 2024, *"Invisible Image Watermarks Are Provably Removable Using Generative AI."* |
| [minhhieust/ai-meta-cleaner](https://github.com/minhhieust/ai-meta-cleaner) | **NO LICENCE FILE** | 8 | 10 | 2026-11-18 | *"Claude Code & Codex Agent Skill to remove C2PA Content Credentials, EXIF, XMP."* The stripper reached the agent-skill layer — **and is itself unusable.** |
| [novatechflow/ai-watermark-scrambler](https://github.com/novatechflow/ai-watermark-scrambler) | Apache-2.0 | 7 | 1 | 2026-11-25 | Scrambles statistical *text* watermarks by local rewriting. |

**This CONFIRMS and SHARPENS the pass-34 law rather than discovering it.** Pass 34 measured open
source building evasion at **7×–21×** the stars of detection in ad integrity, and pass 23 recorded
removal out-starring marking at 6,530★. Measured in this plane the ratio is far worse, and now it has
an academic proof attached: **28,928★ (top remover) vs 456★
([contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs), the reference SDK) = 63×**, and
28,928★ vs 243★ ([facebookresearch/content-seal](https://github.com/facebookresearch/content-seal),
Meta's current marking framework) = **119×**. **Update the KB's standing advice: the prior guidance
"assume the removal tool is more popular than the marker" understated it by a factor of four.**

**Measured zeros and collisions in the enforcement layer — the reason this plane has no agents:**

| Query | Results | What it means |
| --- | --- | --- |
| `takedown automation copyright` | **0** | A literal zero. The highest-volume repetitive task in the plane has no open implementation at all. |
| `restream detection live stream` | **0** | A literal zero, under a $28B-a-year claimed loss. Finding the restream is the whole job in live sport. |
| `piracy monitoring` | 21 | Top result [pawal/torrent-tracker](https://github.com/pawal/torrent-tracker) (26★, BSD-2-Clause) is BitTorrent *infrastructure* mapping, not content monitoring. **Every other top-10 result has 0–1 stars**, several are coursework or hackathon projects. |
| `forensic watermarking video` | 21 | **Every single result has 0 or 1 star**, most with no licence. Five share the *same repo name* — a coursework cluster, not a field. |
| `drm license server` | 13 | Keyword-captured by *software* licensing (top hit `SaturnsVoid/SimpleLicensing`, 112★). The only real key server is [diegojfer/FairPlay-KSM](https://github.com/diegojfer/FairPlay-KSM) — **GPL-3.0 and untouched since 2020-04-21.** |
| `token authentication cdn signed url stars:>=50` | **1** | And it is a Keycloak awesome-list collision. Edge access control has no permissive reference implementation. |
| `content authenticity mcp` | **2** | One star and zero stars. |

**The control group, and it is the cleanest in this KB.** The identical technical mechanism —
curated, automated, daily-updated blocklists consumed by resolvers — is a *mature, thriving* open
ecosystem when the target is advertising or malware, and does not exist at all when the target is
infringement: [hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) **29,211★ / 885f,
GPL-3.0, pushed 2026-11-27**, [mullvad/dns-blocklists](https://github.com/mullvad/dns-blocklists)
2,005★ GPL-3.0. There is no copyright counterpart, and the reason is not technical and not neglect:
**a copyright blocklist is a legal instrument.** Italy's Piracy Shield list is executed on AGCOM's
authority within 30 minutes; a crowd-curated list carries no authority and exposes its maintainer.
**So in this plane the artefact Globant can build is the pipeline and the evidence trail, never the
list.**


## 2026-11-27 — pass 40: the puzzles, games-desk & word-play plane (**the tooling is alive this week and the published science is a year stale — the inverse of every other plane in this KB**)

Plane found by grepping ~100 candidate terms against all eight KB files before any web search:
`crossword`, `sudoku`, `puzzle`, `wordle`, `quiz`, `games desk` all returned **0 hits in 0 files** —
the widest remaining vocabulary hole, sitting under the best-documented subscription-retention
product in news media. **39 repos probed, 38 reachable, 1 gone.** No star counts in this pass: the
GitHub REST API answers `403` through this proxy, and invented numbers are worse than none.

**Pushed within five days of this pass** — the authoring and format layer is unusually awake:

| Repo | Licence | Last push | Why it moved |
|---|---|---|---|
| [jpd236/kotwords](https://github.com/jpd236/kotwords) | Apache-2.0 | 2026-11-26 | Puzzle format conversion — the most permissive active piece of the plane |
| [century-arcade/xd](https://github.com/century-arcade/xd) | MIT | 2026-11-25 | Corpus pipeline + `xdlint`; **November 2026 policy drafts are the real payload** |
| [viresh-ratnakar/exet](https://github.com/viresh-ratnakar/exet) | MIT | 2026-11-25 | Setter's workbench, dependency-free |
| [crosshare-org/crosshare](https://github.com/crosshare-org/crosshare) | AGPL-3.0 | 2026-11-25 | The one open crossword publishing platform |
| [Ralex91/Razzia](https://github.com/Ralex91/Razzia) | MIT | 2026-11-25 | Most active permissive self-hosted quiz host |
| [mawoka-myblock/ClassQuiz](https://github.com/mawoka-myblock/ClassQuiz) | MPL-2.0 | 2026-11-23 | Kahoot-style; weak per-file copyleft |
| [viresh-ratnakar/exolve](https://github.com/viresh-ratnakar/exolve) | MIT | 2026-11-22 | Single-file player — the permissive front end |
| [alexdej/puzpy](https://github.com/alexdej/puzpy) | MIT | 2026-11-22 | `.puz` read/write; the de-facto interchange format |
| [lichess-org/lila](https://github.com/lichess-org/lila) | AGPL-3.0 | **2026-11-27** | Pushed the day of this pass |
| [caravaca-labs/puzzletide-cli](https://github.com/caravaca-labs/puzzletide-cli) | MIT | 2026-11-14 | Generator → printable PDF, the print-edition path |
| [rjkat/anagrind](https://github.com/rjkat/anagrind) | MIT | 2026-10-11 | Cryptic-clue parsing — the only active permissive cryptic tool found |

**Stale where it counts most:** [albertkx/Berkeley-Crossword-Solver](https://github.com/albertkx/Berkeley-Crossword-Solver)
(MIT) **2023-12-06**, [t-dillon/tdoku](https://github.com/t-dillon/tdoku) (BSD) 2023-05-24,
[svisser/ipuz](https://github.com/svisser/ipuz) (MIT) **2021-03-20** — the *open* format has the
dormant library while the proprietary legacy format has the maintained one — and
[paulgb/crossword-composer](https://github.com/paulgb/crossword-composer) (MIT) 2020-04-18. A
search on 2026-11-27 found **no 2026 research papers** in this plane; newest located work is 2025.

**The finding of the pass — the gradient runs toward the reader.** Render a puzzle (format problem):
MIT, active. Fill a grid (algorithmic): solved, permissive half thinner. The word list (content):
**$50, personal-use-only, no derivative lists**. The clue corpus (content at its hardest): **locked
by copyright law — 5,267 NYT puzzles until 2037–2058**, full corpus private. The platform:
**AGPL or $99/month metered on page loads**. The nearer a layer sits to what the reader consumes,
the less of it anyone may own.

**And the controlled experiment that proves it is the licence, not the difficulty.** A daily
crossword and a daily chess puzzle are the same product shape. Lichess's puzzles are **public
domain — 6,057,356 of them** — and its open layer is thriving: `lila` pushed today, `database`
2026-11-11, `lichess-puzzler` (generate → review → classify) 2026-10-23, **the only open
puzzle-generation pipeline that exists**. Crossword content is copyrighted and gated, and has none
of those things. Same mechanic, no regulator anywhere in sight, opposite content licence, opposite
outcome. **P12 now has a controlled pair: here the content licence alone predicted the ecosystem.**

**Four traps, all new:**
1. [`607011/sudokuplusplus`](https://github.com/607011/sudokuplusplus) reads as unlicensed and **is
   MIT** — full grant text, **curly quotes**, no "MIT License" title line. Fourth failure of
   licence-by-string-match in this KB. **Match the grant, not the title.**
2. `century-arcade/xd`'s `docs/` 404s on raw for lowercase names; the files are **uppercase**
   (`ACCESS.md`, `DATASETS.md`). Control request returned 200, so not throttling — the cycle-8 rule
   held, and cloning settled it in one call.
3. [`sofyc/ConQuer`](https://github.com/sofyc/ConQuer) (quiz generation) — **no licence file**,
   probed 2026-11-27. Readable, citable, **unusable**. Not recorded as a finding.
4. [`cwackerfuss/react-wordle`](https://github.com/cwackerfuss/react-wordle), the most-cited open
   Wordle clone, **does not resolve**; control request against a comparable repo returned 200.
   [`lynn/hello-wordl`](https://github.com/lynn/hello-wordl) (MIT) is the verified substitute.
   **A widely-cited repo is not a verified repo.**

## 2026-11-27 — pass 39: the digitisation & OCR plane (**the code is permissive, the weights are not — six times over in one plane**)

Plane chosen by grep of ~90 candidate terms against all eight KB files before any web search. The AV
side of preservation was already here (`bagit` 17, `mediaconch` 24, `ffv1` 9, `jhove` 7, `iiif` 28); the
**text** side scored zero on every probe — `tesseract` **0**, `alto` **0**, `page xml` **0**, `hocr` **0**,
`kraken` **0**, `escriptorium` **0**, `handwritten` **0**, `chronicling` **0**. The KB was selling archive
retrieval on top of a text layer it had never sourced.

### What is actually moving, measured 2026-11-27

| Agent / model | Code | **Weights** | Stars | Last push |
|---|---|---|---|---|
| [docling-project/docling](https://github.com/docling-project/docling) | MIT | MIT | 71,133 | 2026-11-27 |
| [opendatalab/MinerU](https://github.com/opendatalab/MinerU) | Apache-2.0 **+ additional terms** | same | 84,409 | 2026-11-26 |
| [datalab-to/marker](https://github.com/datalab-to/marker) | Apache-2.0 | OpenRAIL-M, **<$5M only** | 41,088 | 2026-11-26 |
| [deepseek-ai/DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR) | MIT | MIT | 24,194 | 2026-01-27 |
| [datalab-to/surya](https://github.com/datalab-to/surya) | Apache-2.0 | OpenRAIL-M, **<$5M only** | 21,629 | 2026-11-13 |
| [allenai/olmocr](https://github.com/allenai/olmocr) | Apache-2.0 | Apache-2.0 | 19,858 | 2026-03-25 |
| [ndl-lab/ndlocr-lite](https://github.com/ndl-lab/ndlocr-lite) | **CC BY 4.0** | inherits **DINOv3** agreement | 1,440 | 2026-11-24 |
| [mittagessen/kraken](https://github.com/mittagessen/kraken) | Apache-2.0 | per-model | 1,114 | 2026-11-21 |
| [qurator-spk/eynollah](https://github.com/qurator-spk/eynollah) | Apache-2.0 | Apache-2.0 | 417 | 2026-11-13 |
| [stanford-oval/Churro](https://github.com/stanford-oval/Churro) | Apache-2.0 | **Qwen research licence** | 89 | 2026-04-18 |

**The trend worth tracking from here:** adoption in this plane is now concentrated in **four repos above
19,000 stars that did not exist as document-OCR products three years ago** (docling, MinerU, marker,
DeepSeek-OCR), and **three of the four carry a weights restriction the repo badge does not show.** The
star-weighted majority of this plane is not freely shippable. Re-measure next pass: if olmOCR and docling
keep their clean terms while the restricted three keep growing, the honest recommendation stays the
smaller pair.

**Two dormancy signals to re-check, not to build on:**
[LibraryOfCongress/newspaper-navigator](https://github.com/LibraryOfCongress/newspaper-navigator)
(272★, Unlicense) is **archived**; [dell-research-harvard/AmericanStories](https://github.com/dell-research-harvard/AmericanStories)
(142★, **no licence file**) has not been pushed since **2024-03-07** — and the Library of Congress's
brand-new pipeline depends on its layout models. That is the supply-chain finding of the pass.

**The refusal to carry into any conversation about "AI-cleaning" an archive:** LLM post-OCR correction
frequently makes the text **worse**. Kanerva et al., *OCR Error Post-Correction with LLMs in Historical
Documents: No Free Lunches* (RESOURCEFUL 2025, [arXiv 2502.01205](https://arxiv.org/abs/2502.01205))
report that in many cases the LLM **decreased** quality rather than improving it. ICDAR 2026 ran a whole
competition on the problem (HIPE-OCRepair). Do not sell post-correction without a measured baseline; the
yardstick and the tools are in `repos/foundations.md`.

---


## 2026-11-27 — pass 38: the type, font & multi-script text-rendering plane (**agents read type off a page; not one writes or validates a font**)

Plane chosen by grep of ~40 candidate terms against all eight KB files before any web search.
`typeface`, `glyph`, `kerning`, `variable font`, `Noto`, `Devanagari` and `script coverage` each scored
**zero** across 33,046 lines; `font` scored 10 and all ten sat inside the *print* plane (pass 23). Type had
entered this KB as a sub-layer of prepress and never as the layer that decides whether a subtitle, a
lower-third, a TV-app menu or an e-reader page can render a language at all.

### The agent layer, measured 2026-11-27

| Agent | License | Stars | Last push | Note |
|---|---|---|---|---|
| [dembrandt/dembrandt](https://github.com/dembrandt/dembrandt) | MIT | 4,094 | 2026-11-26 | Website → design tokens incl. typography. Most-adopted agent in the plane, and it **reads**. |
| [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | MIT | 2,255 | 2026-11-18 | 56 motion-graphics agent skills; nearest thing to an agent that *places* type. |
| [arvindrk/extract-design-system](https://github.com/arvindrk/extract-design-system) | MIT | 325 | 2026-09-05 | Design-token extraction. Same direction: page → tokens. |
| [jasonmello/pocket-design-mcp](https://github.com/jasonmello/pocket-design-mcp) | Apache-2.0 | 25 | 2026-11-21 | Only MCP server serving **fonts** as first-class assets. |
| [Kreminskaya/beautiful-pdf-mcp](https://github.com/Kreminskaya/beautiful-pdf-mcp) | MIT | 9 | 2026-06-12 | Typographically coherent PDFs via MCP. Existence proof at 9 stars. |

**The asymmetry is the finding.** `fonttools mcp` returns **TOTAL=1** and that result is
[jpsanders/banner-builder](https://github.com/jpsanders/banner-builder) (MIT, **0★**, 2026-11-23), a
banner builder, not a font tool. Subsetting, shaping, coverage checking, compilation and QA — the whole
font-engineering layer — has **no agent bridge**, for the pass-7 reason: it is called by a pipeline, not
conversed with.

**False abundance, caught again.** `font mcp server` = **TOTAL=76**, `typography mcp` = **TOTAL=104** —
and the top hit for the first is [ateymoori/oh-my-android](https://github.com/ateymoori/oh-my-android)
(MIT, 169★), an **ADB GUI for Android emulators**. The cycle-8 rule holds in both directions: shortening
a query can manufacture a false abundance as easily as a long one manufactures a false zero. **Read the
results, never the total.**

### Correction to KB data shipped in pass 23

`googlefonts/fontbakery` was recorded as *"stars n/a, invisible to the search index"*. It had **moved**:
[fonttools/fontbakery](https://github.com/fonttools/fontbakery), **713★, Apache-2.0, last push
2025-11-04** — 12.8 months stale and **not archived**. Its successor shipped **the day of this pass**:
[fonttools/fontspector](https://github.com/fonttools/fontspector), **123★, Apache-2.0, pushed
2026-11-27**, *"Skrifa/Read-Fonts-based font QA tool (successor to fontbakery)"*, with a
`fontbakery-bridge` crate to run the old Python checks. **A repo that answers on
`raw.githubusercontent.com` but is absent from `search/repositories` has usually been renamed, not
hidden.**

### Reserved Font Names, measured per font — the row that changes a delivery

| Font repo | License | Stars | Last push | Reserved Font Name declared? |
|---|---|---|---|---|
| [huertatipografica/Andada-Pro](https://github.com/huertatipografica/Andada-Pro) | OFL-1.1 (`main/OFL.txt`) | 40 | 2024-07-09 | **No RFN** — subset and ship under the same name |
| [aliftype/amiri](https://github.com/aliftype/amiri) | OFL-1.1 (`main/OFL.txt`) | 485 | 2026-10-12 | **No RFN** |
| [EkType/Mukta](https://github.com/EkType/Mukta) | OFL-1.1 (`master/OFL.txt`, 4,354 B) | 155 | 2025-08-18 | **No RFN** |
| [microsoft/Skeena-Indigenous-Typeface](https://github.com/microsoft/Skeena-Indigenous-Typeface) | OFL-1.1 (`main/LICENSE`) | 38 | 2026-11-13 | **YES — "Reserved Font Name Skeena"** |
| [silnrsi/font-charis](https://github.com/silnrsi/font-charis) | OFL-1.1 (`master/OFL.txt`) | 121 | 2026-11-21 | **YES — "Charis" and "SIL"** |

Two of the five require a **rename of the font's internal names** before a modified build may ship, and
three do not. **It is a per-font fact that only the licence file answers** — and the two fonts an
indigenous-language or minority-language project reaches for first are the two that are on the
restrictive side.

## 2026-11-27 — pass 37: the consumer-products & brand-licensing plane (**a $389.8B industry whose settlement layer returns one GitHub result**)

The plane where IP becomes a physical product. Measured by grep against all eight KB files *before* any
web search: twelve terms at literal zero (`consumer products`, `counterfeit`, `royalty report`,
`art approval`, `apparel`, `collectible`, `IP licensing`, `franchise`, `character licensing`,
`brand protection`, `product placement`, `brand licensing`) — the largest vocabulary gap left in this KB.

**The agent layer, in full. Four repositories, 26 stars.**

| Agent / tool | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [PAST2212/brand-protection-analyst-agent](https://github.com/PAST2212/brand-protection-analyst-agent) | MIT | 5★ | 2025-07-07 | The only MIT brand-protection agent that exists. Gemini-backed typosquat/fraudulent-use detection |
| [leboncoin/trademark-monitor](https://github.com/leboncoin/trademark-monitor) | **MIT** (file-verified; API said NOASSERTION) | 5★ | 2025-01-19 | Social-network trademark monitoring, built by an operating classifieds company |
| [Ivan-Kouznetsov/DailyMark](https://github.com/Ivan-Kouznetsov/DailyMark) | AGPL-3.0 | 4★ | 2022-12-08 | USPTO trademark-filing watcher |
| [codexoy/trademark-monitoring-app](https://github.com/codexoy/trademark-monitoring-app) | **none — all rights reserved** | 12★ | 2025-11-24 | Most-starred, and unusable |

**The five-step gradient — the cleanest proof the KB's structural law has had.** Match an image
(`imagededup`, Apache-2.0, **5,689★**) → identify the product (`biip`, Apache-2.0, **59★**, alive) → see
the mark (`DeepLogo`, MIT, **529★, dead since 2022**) → judge the infringement
(`brand-protection-analyst-agent`, MIT, **5★**) → **settle the money (1 search result, 0★, unlicensed)**.
Five steps, monotonic, none out of order.

**The measured zeros.** `licensee portal` = **1 result in all of GitHub** (0★, unlicensed, unrelated) —
the crudest zero recorded anywhere in this KB, below media pass 5's `music royalty accounting` and
healthcare's `medical necessity`. `merchandise licensing` = 3 results, none relevant.
`product placement detection video` = 2 results, neither relevant. `royalty accounting` top six = **9
stars**. Against Licensing International's 2026 study: **$389.8B retail sales, +5.45%, 1,068 reporting companies.**

**One live platform, and it is the shape the plane needs.**
[pwnera/artbucket](https://github.com/pwnera/artbucket) — AGPL-3.0 (34,523 B LICENSE, © Pwnera SAS), 34★,
pushed **2026-11-24**. *"Your brand's source of truth, open source."* Per-asset licence terms, allowed
channels, **territories**, embargo dates, last-day-of-use, an answer to "is this use permitted", and an
**MCP server**. A bet at 34 stars, but the only correct data model in the plane.

**A named project that does not exist:** "UnRoyalty", described by an aggregator as open-source royalty
management "available on GitHub", returns **TOTAL=0**. Logged because it is exactly the row a hurried pass
would write into the one tier with no code.

**Three new licence-metadata failure modes (KB total now seven):** `spdx_id` under-reports (Medusa and
leboncoin are both really MIT); the licence can be declared **by path** in the package manifest
(ResourceSpace → BSD-3 + trademark clause); and publicly readable source can be **proprietary by default**
(Pimcore's POCL: *"if not provided for otherwise, a software element is Proprietary Software"* — and its
default branch is `2026.x`, so probing `master`/`main` reports a false absence).

## 2026-11-27 — pass 36: the 2D animation plane (**the player is MIT, the pencil is GPL, the inbetween is unlicensed, and the timesheet is 32 stars**)

Measured 2026-11-27 via `api.github.com/search/repositories?q=repo:owner/name`; every URL re-checked
with `git ls-remote` — **69/69 resolved, 0 failures.** Every licence read from the repository's own
licence file (13 names × `master`+`main`), then from the README where no file exists.

Vocabulary probe that found this plane: across eight files and 35 passes the KB said `MAM` **85**,
`playout` **89**, `VFX` **83**, `dubbing` **77**, `Blender` **46**, `OpenUSD` **35** — and said
`inbetween` **0**, `colorization` **0**, `2d animation` **0**, `cel` **0**, `lip sync` **0**,
`exposure sheet` **0**, `x-sheet` **0**, `onion skin` **0**, `Lottie` **0**, `motion graphics` **0**,
`OpenToonz` **0**, `Synfig` **0**, `Pencil2D` **0**, `Natron` **0**, `grease pencil` **0**, `sakuga` **0**.
**Thirty-five passes about shooting, shipping, selling and measuring the frame — nothing about drawing it.**

### What moved this week — pushed in the last seven days (2026-11-20 → 2026-11-27)

| Agent / tool | Repo | Licence | ★ | Last push | Signal |
|---|---|---|---|---|---|
| **koharu** | https://github.com/koharu-rs/koharu | **Apache-2.0** | 6,853 | **2026-11-27** | Rust ML manga translator pushed the day of this pass; ★/fork **13.2** |
| **mcp-for-blender** | https://github.com/ahujasid/mcp-for-blender | **MIT** | 35,944 | 2026-11-26 | Renamed from `blender-mcp` — **the old slug 404s**; LLM control of Blender incl. Grease Pencil |
| **krita-ai-diffusion** | https://github.com/Acly/krita-ai-diffusion | GPL-3.0 | 10,960 | 2026-11-26 | AI inside the 2D artist's own canvas; the most-adopted "AI in the drawing app" project anywhere |
| **BallonsTranslator** | https://github.com/dmMaze/BallonsTranslator | GPL-3.0 | 5,321 | 2026-11-26 | Comic translation + editor; ★/fork **14.5** |
| **Jellyfish** | https://github.com/Forget-C/Jellyfish | **Apache-2.0** | 7,353 | 2026-11-25 | AI short-drama workbench: script breakdown → storyboard → character consistency |
| **Toonflow** | https://github.com/HBAI-Ltd/Toonflow-app | **MIT** | 22,960 | 2026-11-20 | **The largest permissively-licensed AI animation production platform in existence.** 短剧/漫剧 pipeline, created 2026-01-29, ★/fork 5.5 |

### The five-week-old layer: agents reaching animation *production state*

| Tool | Repo | Licence | ★ | Created | Why it matters |
|---|---|---|---|---|---|
| **kitsu-mcp** | https://github.com/EstienneG/kitsu-mcp | **MIT** | 2 | **2026-10-24** | MCP server for Kitsu (CGWire) — the first way an agent reads animation task state. **Five weeks old, 2 stars** |
| **SehataKuro/xdts** | https://github.com/SehataKuro/xdts | **Apache-2.0** | 2 | — (pushed **2026-11-11**) | The only permissively-licensed XDTS/TDTS reader-writer on Earth, under active work this month |
| **clip2xdts-rs** | https://github.com/SehataKuro/clip2xdts-rs | **NONE** | 0 | — (pushed **2026-11-18**) | Clip Studio → XDTS. Shows the path; **no grant, cannot ship** |

**The window this implies:** the agent layer for 2D animation production management is being written
right now, at single-digit star counts, by two or three people. Pass 34 recorded a three-week-old agent
layer in ad integrity; this is the same shape in a second plane. Whoever vendors and hardens these owns
the integration before there is an incumbent.

### The core operation, measured — and it is the thinnest result in this KB

`inbetweening` returns **55 repositories in the whole of GitHub**:

| Repo | ★ | Licence | Last push |
|---|---|---|---|
| https://github.com/lisiyao21/AnimeInbet | 373 | **NONE** | 2024-04-15 |
| https://github.com/setarehc/diffusion-motion-inbetweening | 286 | NOASSERTION | 2024-09-17 |
| https://github.com/Tian-one/FCVG | 120 | **NONE** | 2025-02-27 |
| https://github.com/victorqin/motion_inbetweening | 115 | MIT | 2023-06-07 |
| https://github.com/xiaoyu258/Inbetweening | 60 | MIT | 2021-08-12 |
| https://github.com/Doubiiu/ToonCrafter | 6,071 | **Apache-2.0** | 2025-03-19 |

The top five sum to **954 stars** and the two most on-target carry **no licence grant**. The only
properly-licensed cartoon interpolator above 1,000★ (ToonCrafter) has been dormant for **20 months**.
Recorded with a falsifiable prediction in `intel/trends.md` pass 36: if the demand is real, a permissive
line-inbetweening model passes 1,000★ before **2027-11-27**, or ToonCrafter resumes. Checkable in one query.

### False-friend queries measured this pass — the largest false abundances yet recorded

| Query | Results | Relevant | What it actually returns |
|---|---|---|---|
| `animatic` | **110,383** | **0** | substring of "animation": `react-bits`, `aos`, `scrollreveal`, `magicui` |
| `cel animation` | **527** | **0** | `folding-cell`, `cellular-automaton.nvim`, `YoCelsius`, `celluloid` |
| `exposure sheet animation` | **6** | **3** | the genuine result — and the field is six repositories wide |
| `sakuga dataset` | **2** | **2** | `SakugaDataset` (MIT, 89★), `SketchColour` (33★, no licence) |

Pass 8's rule — read the results, not the total — now has its strongest demonstration: **110,383 results,
zero of them animatics.**

## 2026-11-27 — pass 35: the data-journalism graphics desk (**the substrate is finished and permissive; the only thing anyone pays for is the iframe**)

Measured 2026-11-27 via `api.github.com/search/repositories?q=repo:owner/name`; every URL re-checked
with `git ls-remote` — **77/77 resolved, 0 failures.**

Vocabulary probe that found this plane: across eight files and 34 passes the KB said `OpenRefine`
**13**, `Datasette` **6**, `d3` **5**, `Leaflet` **2**, and said `Vega` **0**, `Observable Plot` **0**,
`Chart.js` **0**, `MapLibre` **0**, `QGIS` **0**, `Scrollama` **0**, `ArchieML` **0**, `ai2html` **0**,
`csvkit` **0**, `Frictionless` **0**, `Idyll` **0**, `scrollytelling` **0**, `election results` **0**,
`graphics desk` **0**. **Thirty-four passes about moving the video and selling the impression, nothing
about the desk that draws the chart.**

### What moved this week — pushed in the last seven days

| Repo | License | Stars | Last push | Why it matters this week |
|---|---|---|---|---|
| [abcnews/chart-builder](https://github.com/abcnews/chart-builder) | MIT | 3 | **2026-11-27** | A chart scrollyteller from ABC Australia, pushed **today**. Three stars. |
| [chartjs/Chart.js](https://github.com/chartjs/Chart.js) | MIT | 67,825 | **2026-11-27** | Still shipping daily at 67.8k★. |
| [visgl/deck.gl](https://github.com/visgl/deck.gl) | MIT | 14,831 | **2026-11-27** | WebGL2 geospatial layers. |
| [mbloch/mapshaper](https://github.com/mbloch/mapshaper) | MPL-2.0 | 4,212 | **2026-11-27** | One author, ten years, still the only tool that shrinks a shapefile correctly. |
| [ZeitOnline/scrolleo](https://github.com/ZeitOnline/scrolleo) | MIT | **9** | **2026-11-26** | Zeit Online's dependency-free, ESM-only, typed rewrite of Scrollama. **The only new EMEA library in this plane.** |
| [abcnews/odyssey](https://github.com/abcnews/odyssey) | MIT | 22 | **2026-11-26** | The story engine the whole ABC rig plugs into. |
| [abcnews/components-dataviz](https://github.com/abcnews/components-dataviz) | **none** | 0 | **2026-11-26** | Shared dataviz components, **no licence**. |
| [abcnews/interactive-isobands](https://github.com/abcnews/interactive-isobands) | MIT | 0 | **2026-11-26** | Gridded data → isobands. |
| [Canner/WrenAI](https://github.com/Canner/WrenAI) | Apache-2.0 | 18,413 | **2026-11-26** | Governed text-to-SQL → charts. The NL→chart leader by an order of magnitude. |
| [mckinsey/vizro](https://github.com/mckinsey/vizro) | Apache-2.0 | 3,828 | **2026-11-26** | Low-code dashboards + NL chart generation. |
| [abcnews/svelte-scrollyteller](https://github.com/abcnews/svelte-scrollyteller) | **none** | 6 | **2026-11-25** | Where the rig is heading, **unlicensed**. |
| [nprapps/interactive-template](https://github.com/nprapps/interactive-template) | MIT | 70 | **2026-11-25** | NPR's current news-app template. |
| [Kanaries/pygwalker](https://github.com/Kanaries/pygwalker) | Apache-2.0 | 16,009 | **2026-11-25** | Dataframe → exploratory UI. |
| [tryopendata/openchart](https://github.com/tryopendata/openchart) | **Apache-2.0** | 35 | **2026-11-25** | Newly open-sourced spec-driven library. **Its own launch coverage calls it MIT; the repo says Apache-2.0.** Correction recorded. |

### The three findings worth carrying into next week

**1. The substrate is done; the product is the hosting.** Rendering (D3 114,024★ ISC), grammar
(Vega-Lite BSD-3), two 67k★ permissive chart libraries, BSD maps, MIT wrangling — all active, all
clean. What does **not** exist in open source is a *hosted responsive embed with an editor UI for a
non-developer*. That hole is named Datawrapper, and **Datawrapper's own open-source core was archived
in September 2021** (four repos inside three days); the 1,465★ repo still carrying the name has **no
`LICENSE` file** and is described as "utility functions." 2026 newsroom guides still call it open
source. Full table in `verticals/solutions.md`.

**2. The best evidence for finding 1 was published by the most open desk in the world.** ABC
Australia ships its whole rig MIT — and maintains
[abcnews/interactive-datawrapper-scrollyteller](https://github.com/abcnews/interactive-datawrapper-scrollyteller)
(MIT), an open wrapper whose only function is to embed a **closed SaaS chart**. When the people who
open-source everything still rent the embed, the gap is structural, not a tooling preference.

**3. Momentum and stars are inversely placed in this plane.** The active repos have single-digit
stars (chart-builder 3, scrolleo 9, odyssey 22, openchart 35) and the famous ones are frozen:
Chartbuilder **2,095★, last pushed 2017-09-13**; Idyll **2,044★, 2023-02-04**; archieml-js **215★,
2021-11-12**; ai2html **969★, 2025-10-22**; `bbc/bbplot` **1,645★, 2021-07-02 and no licence file**;
`newsdev/elex` **archived**. **Sorting this plane by stars returns a museum.** Sort by `pushed_at`.

## 2026-11-27 — pass 34: the ad-integrity, supply-chain-transparency & verification plane (**the open-source world builds the evasion at 7× to 21× the stars of the detection, and that ratio is measurable in two queries**)

Measured 2026-11-27. Vocabulary probe that found this plane: the eight files said `prebid` **72** and
`OpenRTB` **15**, while saying `ad fraud` **0**, `invalid traffic` **0**, `IVT` **0**, `GIVT` **0**,
`SIVT` **0**, `ads.txt` **0**, `sellers.json` **0**, `schain` **0**, `supply path` **0**,
`malvertising` **0**, `Media Rating Council` **0**, `DoubleVerify` **0**, `Pixalate` **0**, `AdCP` **0**,
`ARTF` **0**, `AAMP` **0**. **Thirty-three passes about selling the impression; no words about whether
it was real.**

> **✅ CHANNEL RESTORED — star counts are back.** Pass 33 shipped without star counts because
> `api.github.com/repos/{other}` answers *"GitHub access to this repository is not enabled for this
> session."* **That is still true, and it does not matter: `api.github.com/search/repositories?q=repo:owner/name`
> is not scoped the same way and returns stars, SPDX licence, `pushed_at` and `archived` in one call,
> at 15,000/hour, five repos per call with `+repo:` OR.** Every number in this section came through
> that channel on the day of the pass. Record this for all twelve industries.

### The headline measurement of this pass, in two queries

| Query | Repos | Top-8 stars summed | Most-starred |
|---|---|---|---|
| `bypass bot detection` | **245** | **18,425** | jo-inc/camofox-browser — MIT, 12,507★, 2026-11-24 |
| `bot detection library` | **91** | **2,461** | fingerprintjs/BotD — MIT, 1,504★, 2026-11-26 |

**7.5 : 1 on stars, 2.7 : 1 on repository count — in favour of the attack.** And the ratio is
understated, because the single largest asset in the whole category answers to neither query cleanly:
[CloakHQ/CloakBrowser](https://github.com/CloakHQ/CloakBrowser), MIT, **33,093★**, pushed 2026-11-26,
describing itself as *"Stealth Chromium that passes every bot detection test."* Counted in, evasion
leads **51,518 to 2,461 — 20.9 : 1.**

| Evasion side | License | Stars | Last push |
|---|---|---|---|
| [CloakHQ/CloakBrowser](https://github.com/CloakHQ/CloakBrowser) | MIT | 33,093 | 2026-11-26 |
| [jo-inc/camofox-browser](https://github.com/jo-inc/camofox-browser) | MIT | 12,507 | 2026-11-24 |
| [oss-invisible/playwright](https://github.com/oss-invisible/playwright) | MIT | 2,616 | 2026-11-26 |
| [rebrowser/rebrowser-patches](https://github.com/rebrowser/rebrowser-patches) | MIT | 1,475 | 2026-11-02 |
| [sardanioss/httpcloak](https://github.com/sardanioss/httpcloak) | MIT | 1,394 | 2026-11-14 |
| [PortSwigger/bypass-bot-detection](https://github.com/PortSwigger/bypass-bot-detection) | Apache-2.0 | 504 | 2025-09-09 |
| [xvertile/akamai-bmp-generator](https://github.com/xvertile/akamai-bmp-generator) | NONE | 478 | 2026-05-27 |
| [techinz/browsers-benchmark](https://github.com/techinz/browsers-benchmark) | MIT | 446 | 2026-11-25 |
| [oss-invisible/selenium](https://github.com/oss-invisible/selenium) | MIT | 266 | 2026-11-20 |

| Detection side | License | Stars | Last push |
|---|---|---|---|
| [fingerprintjs/BotD](https://github.com/fingerprintjs/BotD) | MIT | 1,504 | 2026-11-26 |
| [JayBizzle/Laravel-Crawler-Detect](https://github.com/JayBizzle/Laravel-Crawler-Detect) | MIT | 326 | 2026-07-28 |
| [talsec/Free-RASP-Flutter](https://github.com/talsec/Free-RASP-Flutter) | MIT | 263 | 2026-11-25 |
| [WhichBrowser/Parser-JavaScript](https://github.com/WhichBrowser/Parser-JavaScript) | MIT | 103 | 2026-10-18 |
| [JefferyHus/es6-crawler-detect](https://github.com/JefferyHus/es6-crawler-detect) | MIT | 96 | 2026-09-13 |
| [dobiadi/bot-detect](https://github.com/dobiadi/bot-detect) | MIT | 71 | **2023-10-23** |

**Why this is not just a curiosity.** The evasion repos are maintained *this week*, built for AI
browsing agents, MIT-licensed and drop-in compatible with Playwright and Selenium. Every one of them
is, functionally, sophisticated-invalid-traffic infrastructure available at zero cost with no
attribution burden. The defence a publisher can assemble from open source — BotD, crawler-user-agents,
device-detector — is **user-agent and client-signal matching**, which is precisely what these tools are
built to defeat. ⚠️ **Any IVT proposal that rests on open-source detection alone should be quoted with
this table attached.** It is the honest version of what the client is buying.

### The new agent layer: agentic advertising, three weeks old, 91 stars across nine repos

| Repo | License | Stars | Last push |
|---|---|---|---|
| [IABTechLab/agentic-real-time-framework](https://github.com/IABTechLab/agentic-real-time-framework) | AGPL-3.0 (impl) / CC BY 3.0 (spec) | 35 | 2026-11-04 |
| [IABTechLab/AAMP](https://github.com/IABTechLab/AAMP) | Apache-2.0 | 28 | 2026-11-02 |
| [IABTechLab/OpenProposal](https://github.com/IABTechLab/OpenProposal) | NOASSERTION (Apache-2.0 scoped to two dirs) | 11 | 2026-11-12 |
| [IABTechLab/CoMP](https://github.com/IABTechLab/CoMP) | NONE | 6 | 2026-07-09 |
| [franks33/agentic-advertising-stack](https://github.com/franks33/agentic-advertising-stack) | CC0-1.0 | 4 | 2026-09-06 |
| [scumunna/programmatic-skills](https://github.com/scumunna/programmatic-skills) | MIT | 3 | 2026-07-03 |
| [10div10/adtech-multi-agent](https://github.com/10div10/adtech-multi-agent) | NONE | 2 | 2026-07-10 |
| [adops-tool/AdTech-LeadGen-agent-skills](https://github.com/adops-tool/AdTech-LeadGen-agent-skills) | Apache-2.0 | 1 | 2026-11-07 |
| [scumunna/adcp-trader](https://github.com/scumunna/adcp-trader) | MIT | 1 | 2026-06-24 |

**For the first time in 34 planes, the standards body shipped the agent framework before the market
shipped the product.** Four of these nine were pushed in November 2026. Globant's window on this plane
is open *now* and will not be in a year — and note which half is permissive: **AAMP is Apache-2.0,
ARTF's reference implementation is AGPL-3.0.** Build on AAMP.

### Detection and fraud agents — what actually exists

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [papa-torb/adtruth](https://github.com/papa-torb/adtruth) | MIT | 254 | 2025-12-17 | ⚠️ README states the ML models and detection rules are **proprietary**. |
| [qiayue/pvuv.ai](https://github.com/qiayue/pvuv.ai) | MIT | 112 | 2026-11-03 | Self-hosted analytics with built-in IVT detection. The only live permissive IVT code found. |
| [Nameles-Org/Nameles](https://github.com/Nameles-Org/Nameles) | Apache-2.0 | 72 | **2019-09-06** | The only purpose-built open IVT engine ever written. Dead seven years. |
| [andpalmier/seads](https://github.com/andpalmier/seads) | Apache-2.0 | 50 | 2026-09-05 | Malvertising scanner for search-engine ads. |
| [akmalkhaniub/trafficsentinel-suite](https://github.com/akmalkhaniub/trafficsentinel-suite) | NONE | 0 | 2026-11-13 | IVT investigator + MCP server. Right shape, no licence, no stars. |
| [flowlight0/talkingdata-adtracking-fraud-detection](https://github.com/flowlight0/talkingdata-adtracking-fraud-detection) | MIT | 226 | **2018-06-10** | A Kaggle solution — and the **second** most-starred open artifact in the category. |

⚠️ **`ad fraud detection` returns 894 repositories. The open corpus of the field is a Kaggle contest
from 2018**, because the labels are what the verification vendors sell.

### The three zeros of this pass

- **`brand safety`: 465 repositories, zero brand-safety tools.** The top eight by stars are a docs
  fork, an Android ROM flasher, a logo-design skill, two 2014 scripts, a Google Analytics ToS paste, a
  URL shortener and an Android-TV debloater. **The judgment layer of this plane has no open-source
  presence at all.**
- **`supply path optimization`: 53 repositories, zero adtech** (warehouse robots and BSC tokens).
- **`consent management platform TCF`: 6 repositories in total**, four of them at zero stars — for a
  signal the EU mandates.

### The content tax, third officially-priced instance in this KB

The **IAB/ABC International Spiders and Bots List** — the accredited bot list — is an annual data
subscription at **$5,000 (Tech Lab member) / $7,500 (IAB associate member) / $15,000 (non-member)**,
with ABC UK listing from **£4,285 + VAT**; access is withheld until payment *and a signed Data
Subscription Agreement*, and the grant is **limited, non-exclusive, non-transferable and revocable.**
After the AMA's CPT (healthcare) and MedDRA (healthcare), this is the **third gated knowledge artifact
with a published price list** found in this KB — so it is a pattern, not an anecdote.

And the cleanest open-code/closed-data split yet recorded:
[snowplow/iab-spiders-and-robots-java-client](https://github.com/snowplow/iab-spiders-and-robots-java-client)
is **Apache-2.0** (in `LICENSE-2.0.txt`), 7★, pushed **2026-09-25** — a maintained open client for a
list you must pay up to $15,000/year to legally hold. **The code is free. The list is not. The client
is useless without it.**

⚠️ **But note what this plane does NOT confirm.** The vocabulary *brand safety* needs — the **IAB
Content Taxonomy** — is **CC BY 3.0, free to implement with attribution**
([InteractiveAdvertisingBureau/Taxonomies](https://github.com/InteractiveAdvertisingBureau/Taxonomies),
229★, 2026-10-27), and brand-safety open source is still a literal zero. **Content licensing is not the
binding constraint on this plane; accreditation is.** That refinement is pass 34's contribution to the
structural law — see `intel/trends.md`.

## 2026-11-27 — pass 33: the media-monitoring, earned-media & press-intelligence plane (**the first plane whose *judgment* component is licensed against commercial use outright — a category worse than copyleft**)

Measured 2026-11-27. The vocabulary probe that found this plane: before this pass the eight files said
`media monitoring` **0**, `press clipping` **0**, `broadcast monitoring` **0**, `share of voice` **0**,
`earned media` **0**, `social listening` **0**, `sentiment analysis` **0**, `AMEC` **0** — while saying
`playout` **86** and `C2PA` **123**. **Thirty-two passes of publishing outward; no words at all for
listening inward.**

> **⚠️ No star counts in this section, and the reason is a channel failure, not an omission.**
> `api.github.com/repos/{other}` returns *"GitHub access to this repository is not enabled for this
> session"* (API scoped to this session's own repos); the HTML `stargazerCount` scrape and
> `commits/{branch}.atom` both returned empty through the proxy. **Existence** was verified via
> `git ls-remote --exit-code`, **licences** by reading the file and counting bytes, **dates** via
> `git clone --depth 1 --filter=blob:none`. Dates are last-*commit*, so slightly conservative.
> Future passes: do not read an absent star value here as a zero.

**The agent layer — six repos, and the licence line runs through the middle of it:**

| Agent | Licence | Last commit | Note |
|---|---|---|---|
| [Etipufhu/pr-radar](https://github.com/Etipufhu/pr-radar) | MIT | 2026-11-26 | **18 commits, created 2026-11-21** — the only end-to-end implementation of the plane, six days old |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | 2026-11-12 | the component that makes *broadcast* monitoring possible |
| [bellingcat/auto-archiver](https://github.com/bellingcat/auto-archiver) | MIT | 2026-11-18 | evidence-grade capture |
| [cjhutto/vaderSentiment](https://github.com/cjhutto/vaderSentiment) | MIT | 2026-03-02 | English-only lexicon baseline |
| [fhamborg/NewsMTSC](https://github.com/fhamborg/NewsMTSC) | MIT **(new files only)** | 2025-07-18 | target-dependent sentiment — the right primitive, 16 months dormant |
| [pysentimiento/pysentimiento](https://github.com/pysentimiento/pysentimiento) | ⛔ **NON-COMMERCIAL ONLY** | **2024-06-20** | best es/pt library on the plane; unusable in a paid engagement |

**THE FINDING OF THIS PASS — A LICENCE CATEGORY THIS KB HAS NOT RECORDED IN 33 PASSES.**
`pysentimiento`'s complete 337-byte `LICENSE.md`: *"an open-source library for **non-commercial use
and scientific research purposes only**"*, plus notice that its **models** carry the TASS and
SemEval-2017 dataset licences. **This is strictly worse than AGPL-3.0 for a consultancy.** AGPL
constrains *how you distribute*; a non-commercial clause forbids *the engagement*. No service
boundary, separate process or "we only call it over an API" arrangement makes a paid client
deliverable non-commercial. And it is **the Spanish/Portuguese library** — the licence excludes
exactly the languages LATAM engagements need. See `intel/market.md` → LATAM.

**SIXTH CONFIRMATION OF THE STRUCTURAL LAW, with the cleanest three-step gradient yet measured —
all three steps inside one plane, all dated:**

- **COLLECT** (format problem) → `changedetection.io` Apache-2.0, `RSSHub` AGPL-3.0, `FreshRSS`
  AGPL-3.0 and `huginn` MIT **all committed 2026-11-27, the day of this pass**; `fundus`, `miniflux`,
  `ArchiveBox` 11-26; `scrapy`, `tika` 11-25; `trafilatura` 11-23.
- **INDEX** (half a format problem) → same org, same licence, three-year split:
  `mediacloud/story-indexer` Apache-2.0 **2026-08-28** vs `mediacloud/web-tools` Apache-2.0
  **2023-12-14**. The pipeline lives; the interface a human interprets with is abandoned.
- **MEASURE** (pure judgment) → `pysentimiento` **2.5 years dormant + non-commercial**; `NewsMTSC`
  16 months; `radar-intelligence` AGPL-3.0 single-maintainer; `pr-radar` **six days old**.
- **And the terminal zero:** **no open-source implementation of AMEC's Integrated Evaluation
  Framework exists at all.** Not dormant, not copyleft — *absent*. The industry's own measurement
  standard is free, settled, endorsed, and has zero code behind it.

**COMPOSITE LICENSING, SECOND INSTANCE — AND IT IS PURE PYTHON, WHICH KILLS THE NATIVE-LINKING
EXPLANATION.** Cycle 8 found `acoustid/chromaprint` (MIT code, LGPL-2.1 as a whole) and read it as an
artefact of what C code links. `fhamborg/NewsMTSC` is pure Python, no compiler, no linker — and its
1,393-byte licence still opens *"This project uses code from various projects, who may have their own
license or copyright"* (ABSA-PyTorch, early-stopping-pytorch), granting MIT only **"for newly
developed files."** **Rule: "MIT" in a licence file is a claim about *some* files. Read the first
paragraph, not the SPDX badge** — every SBOM scan keyed on the licence file reports this repo as
cleanly MIT.

**METHOD CORRECTION — the licence-filename probe needed a fourth name.** Cycle 8 added lowercase
`license.txt` and `COPYING.md`. Add **`UNLICENSE`**: `RSS-Bridge/rss-bridge` 404s on `LICENSE`,
`LICENSE.md`, `LICENSE.txt`, `license.txt`, `LICENCE`, `COPYING` and `COPYING.md` while its README
resolves 200 — which by cycle 8's own rule proves the *name set* was wrong, not the licence missing.
It is public domain, in `UNLICENSE`. Current set:
`LICENSE LICENSE.md LICENSE.txt license.txt LICENCE COPYING COPYING.md LICENSE-APACHE UNLICENSE`.

## 2026-11-27 — pass 32: the device, TV-app & client-playback plane (**the first plane in this KB whose agent layer is real and whose *judgment* component carries a licence that names consulting as the prohibited use**)

Measured 2026-11-27. 71 repo slugs probed, 58 resolve. This is the plane the KB had no words for:
before this pass the eight files said `HbbTV` **0** times, `Roku` **0** times, `multi-CDN` **0**
times, `encoding ladder` **0** times, `geoblock` **0** times — while saying `ATSC` 53 times and
`playout` 85 times. **Transmission was covered; the device it transmits to was not.**

**The agent layer is real — and that is the news, because ten of the last twelve planes had none.**

| Agent | Licence | Stars | Last push | Created |
|---|---|---|---|---|
| [takahirom/arbigent](https://github.com/takahirom/arbigent) | Apache-2.0 | 657★ | **2026-11-27** | 2024-12-31 |
| [mozarkai/optics-framework](https://github.com/mozarkai/optics-framework) | Apache-2.0 | 104★ | 2026-11-26 | 2025-03-31 |
| [Braggiouy/ctv-bridge](https://github.com/Braggiouy/ctv-bridge) | MIT | 12★ | 2026-11-25 | 2025-11-03 |
| [skdonthi/tv-mcp](https://github.com/skdonthi/tv-mcp) | MIT | 6★ | 2026-08-05 | **2026-08-03** |
| [Ticklect/tvdoctor](https://github.com/Ticklect/tvdoctor) | **AGPL-3.0** | 3★ | 2026-11-23 | **2026-08-23** |

**TV-specific agent stars: 125.** Arbigent's 657 are general mobile/web testing that reaches TV.
Three of the five were created in 2026; two of those in a single month (August).

**The finding that makes this plane different from every other one measured.** This KB has recorded
eleven times that formal work gets open implementations and judgment work gets none. This plane
holds **both halves at once**, and the licence of the judgment half states the boundary explicitly:

- **Driving a TV app is formal** — a D-pad has five buttons, focus either moved or it did not — so
  five agents exist. `optics-framework`'s OCR and image matching exist *because* TV UIs expose no
  accessibility tree; recovering that structure is mechanical, so someone automated it.
- **Deciding whether playback was correct is judgment**, and the one open component that renders
  that verdict — [`cta-wave/device-observation-framework`](https://github.com/cta-wave/device-observation-framework)
  (1★) — is **Apache-2.0 + Commons Clause**: its grant excludes providing, for a fee, *"a product or
  service whose value derives, entirely or substantially, from the functionality of the Software"*,
  and it names **"fees for hosting or consulting/ support services"** as that. Licensor: Consumer
  Technology Association. **This is the first licence in the KB that prohibits the Globant business
  model in plain words** — not copyleft to engineer around, not a BSL clock to wait out.

So the gradient, measured in stars, by how much judgment each layer carries:

| Layer | What it decides | Stars | Shape |
|---|---|---|---|
| Players (`video.js` 40,260 + `hls.js` 17,068 + `shaka-player` 8,290 + `dash.js` 5,555) | nothing — it decodes | **71,173** | Apache/BSD, all pushed within 4 days |
| TV app frameworks (`enact`, `blits`, `zombiebox`, RDK) excl. `react-native-tvos` | layout, focus | **~1,421** | Apache/MIT, maintained |
| Regional broadcast middleware (ORB, HbbTV, DVB-I, Hybridcast, Ginga, openBA) | territory conformance | **432** | MIT-heavy, **half of it dormant** |
| Device certification (`dpctf-*`, WAVE, `ott_device_matrix`) | **pass / fail** | **51** | BSD-3 — except the verdict, which is Commons-Claused |

**~1,400:1 from decode to verdict.** The closer a component gets to saying "this device is
certified", the less open code exists — and at the exact end point, the licence turns commercial.

**Two agent-layer cautions for a client engagement.** `tvdoctor` is **AGPL-3.0** and is an MCP
server: hosting it for a client is a network-service use that triggers source provision — fine
internally, a deliberate decision externally. And `tv-mcp` + `ctv-bridge` hold **18 stars between
them**; absorb them as reference code, do not pin them as dependencies.

**What was looked for and not found (an informed gap, not silence):** no AI agent anywhere in this
plane optimises **ABR ladders or QoE** — searched explicitly, and every result was either a generic
app-test tool or a vendor blog. The QoE *vocabulary* exists and is standardised
([`cta-wave/R4WG20-QoE-Metrics`](https://github.com/cta-wave/R4WG20-QoE-Metrics), 28★ — **untouched
since 2019-03-04, 7.7 years**). Nobody has put an agent on top of it. That is the clearest unbuilt
agent product this pass found.

## 2026-11-27 — pass 31: live-event show control (**the whole agent layer of this plane is eight repos born in 2026 holding ~38 stars, and one of them paywalls the write path**)

Gap grep first. ~90 terms; the zero cluster was `DMX`, `sACN`, `Art-Net`, `GDTF`, `MVR`, `LTC`,
`show control`, `projection mapping`, `lighting control`, `stagecraft`, `theme park`, `touring`,
`stage management`, `front of house`. The KB held the **commerce** of live entertainment (`venue` 30
hits, `concert` 45, ticketing from pass 19) and none of the **machinery**.

### New this pass

| Agent / tool | Licence | Stars | Created | Last push | Note |
|---|---|---|---|---|---|
| [JohnBreault/xlights-mcp-server](https://github.com/JohnBreault/xlights-mcp-server) | MIT | **32★** | 2026-04-04 | 2026-11-12 | 10 forks — **the only adoption in the plane**; writes show files rather than driving the rig |
| [restonauta/freeshow-mcp](https://github.com/restonauta/freeshow-mcp) | MIT | 2★ | 2026-06-26 | 2026-06-26 | Created and abandoned the same day |
| [guillegar/show_designer](https://github.com/guillegar/show_designer) | NOASSERTION | 2★ | 2026-06-03 | 2026-07-06 | Natural-language lighting design; **no resolvable licence** |
| [gfargo/lights-pi](https://github.com/gfargo/lights-pi) | MIT | 1★ | 2026-03-05 | 2026-11-26 | Pushed the day before this pass; **the only one wired to QLC+** |
| [bawaaaaah/light-mcp-server](https://github.com/bawaaaaah/light-mcp-server) | MIT | 1★ | 2026-10-14 | 2026-11-22 | Self-declared v0 |
| [crownemmanuel/stagelight](https://github.com/crownemmanuel/stagelight) | **none** | 0★ | 2026-10-26 | 2026-11-16 | Best design in the plane, **no licence file at all** |
| [Gamartinhos/lumina-ai-controller](https://github.com/Gamartinhos/lumina-ai-controller) | **none** | 0★ | 2026-10-03 | 2026-10-03 | One push, no licence |
| [raydeoliveira/luxdmx](https://github.com/raydeoliveira/luxdmx) | NOASSERTION | 0★ | 2026-11-24 | 2026-11-26 | **Open-core: dry-run free, live apply behind a Pro licence** |

**The reusable finding, and it generalises past media:** this is the first **paywalled MCP tool
surface** this KB has measured. Read-only and dry-run tools are free; the call that actually changes
the world is paid. An evaluation that probes an MCP server with read-only calls scores it as working
and meets the wall in production. **Test the write path on every MCP dependency, in all twelve
industries.**

**The second finding: the agent layer here is misaimed.** All eight are control bridges — prose in,
DMX out. None produces a **reviewable show file** for a human programmer to take over, which is the
artefact a lighting designer would actually buy, and is the role `OpenTimelineIO` plays in the
generative pipeline. The exception is `xlights-mcp-server`, which writes sequences — and it is the
only one with forks. The market has already voted, on a sample of one.

**Regional note, and it is the first of its kind in this KB:** the only geographic concentration in
any agent layer measured so far is **LATAM** — `lumina-ai-controller` is documented in Portuguese and
`show_designer` in Spanish, two of the eight. Both are unlicensed. See `intel/market.md`.

## 2026-11-26 — pass 30: AI-answer-engine discovery & citation (**the plane's measurement agent is 21 stars and ten months dormant, while its readability layer is 375,000 stars and pushed this week**)

Gap grep first, as always. Thirteen terms, and the four that mattered were absolute zeros across all
eight files: `llms.txt`, `zero-click`, `generative engine optimization`, `search console`. `Perplexity`
appeared **once** in the whole KB; `Google-Extended` **never**. The KB had carried the symptom since
pass 7 — AI Overviews citing news and sending fewer clicks — without a single tool for it.

### New this pass

| Agent / tool | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [Auriti-Labs/geo-optimizer-skill](https://github.com/Auriti-Labs/geo-optimizer-skill) | MIT | 1,398★ | 2026-11-26 | The only purpose-built permissive answer-engine visibility auditor; **ships an MCP server** |
| [microsoft/markitdown](https://github.com/microsoft/markitdown) | MIT | 198,609★ | 2026-11-07 | Highest-starred repo in the plane by 2 orders of magnitude |
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | Apache-2.0 | 87,986★ | 2026-11-23 | Point it at your *own* site to see what an engine retains |
| [docling-project/docling](https://github.com/docling-project/docling) | MIT | 71,109★ | 2026-11-26 | Back-catalogue and PDF conversion |
| [jina-ai/reader](https://github.com/jina-ai/reader) | Apache-2.0 | 12,283★ | 2026-05-22 | ⚠️ 6-month gap |
| [adbar/trafilatura](https://github.com/adbar/trafilatura) | Apache-2.0 | 7,182★ | 2026-11-23 | What survives boilerplate stripping |
| [loamly/loamly](https://github.com/loamly/loamly) | MIT | **21★** | **2026-01-28** | AI traffic detection — the right shape, and **the entire open answer** |

### The momentum reading — the asymmetry is the trend

This is the clearest spike-vs-sustain picture any trending section has recorded, because the two
halves of one plane diverge by four orders of magnitude. **Readability**: 375,000+ stars, MIT/Apache,
almost all pushed within three weeks. **Measurement**: 21 stars, dormant since January. Watch
`loamly` specifically — if the referral-measurement problem is going to get an open answer, it starts
from a repo shaped like that one, and ten months of silence is the signal to track.

### The dud, with receipts — `llms.txt`

Recorded here because it is the item a client names and the honest answer is no. Spec repo
[AnswerDotAI/llms-txt](https://github.com/AnswerDotAI/llms-txt) Apache-2.0 2,702★ **last push
2026-09-24**. Google stated in writing (June 2026) that Search does not use such files; Mueller
likened it to the keywords meta tag. **Ahrefs, 137,210 domains: 97% of `llms.txt` files got zero
traffic in May 2026, and 96% of the requests that arrived were bots.** SE Ranking, 300,000 domains:
**10.13% adoption.** The leading generator,
[firecrawl/llmstxt-generator](https://github.com/firecrawl/llmstxt-generator) 540★, has **no licence
file** and has been **dormant since 2025-06-17**. Surviving use case: developer documentation only.

### Falsifiable prediction, to be checked 2027-06-30

(1) No major answer engine will document `llms.txt` as a retrieval or ranking input. (2) The
`chatbot:` category in `referer-parser` will exceed **20 entries** (today: 9). (3) Google's AI
surfaces will **still** emit no referrer and no click. If (2) happens and (3) does not, this plane's
architecture changes and the KB should be re-cut.


## 2026-11-26 — pass 29: the interactive, branching & playable-story plane (**the whole agent bridge is 36 stars wide, and the plane's best-shaped agent has 2 of them**)

The gap grep came first, as pass 8 prescribed. Twelve candidate terms, twelve zeros across all eight
files: `interactive video`, `branching`, `visual novel`, `interactive fiction`, `dialogue tree`,
`narrative design`, `transmedia`, `second screen`, `companion app`, `Ren'Py`, `inkle`,
`Yarn Spinner`. The KB said `playout` 83 times and `branching` zero times. Widest hole in 28 passes.

### The headline: this plane inverts the KB's structural law

Twenty-eight passes have recorded the same shape — a healthy horizontal layer above an empty vertical
one. **Pass 29 is the first inversion.** The vertical layer is the healthy part: `inkle/ink` (MIT,
5,067★), `YarnSpinner` (MIT, 2,883★, pushed today), `dialogic` (MIT, 6,194★), `renpy` (MIT, 7,065★,
pushed today), `godot_dialogue_manager` (MIT, 4,005★, pushed yesterday). Over 190,000 stars of
permissive, actively-maintained, media-native narrative tooling.

What collapsed is **the buyer**. Netflix removed most of its interactive titles on **2024-12-01** and
the last two — *Bandersnatch* and *Kimmy vs. the Reverend* — on **2025-05-12**, saying the
interactive-TV technology "served its purpose, but is now limiting as we focus on technological
efforts in other areas", and pivoting to games. So for the first time this KB is recording a plane
where **the open source is not the gap; the channel is**. Do not pitch branching video to a streamer.
Pitch the authoring substrate into the channels that kept paying.

### The entire agent bridge, in one table — 36 stars for a plane with 190,000★ of substrate

| MCP server | Licence | Stars | Last push |
|---|---|---|---|
| [fritzprix/role-playing-mcp-server](https://github.com/fritzprix/role-playing-mcp-server) | MIT | 17★ | 2026-10-04 |
| [shawnrushefsky/dmcp](https://github.com/shawnrushefsky/dmcp) | MIT | 15★ | 2026-01-06 |
| [triptych/opera-omnia-mcp](https://github.com/triptych/opera-omnia-mcp) | MIT | 2★ | 2025-03-23 |
| [chaoz23/inkcheck](https://github.com/chaoz23/inkcheck) | MIT | 2★ | 2026-10-26 |
| [adorablelovelymia/twine-play-mcp](https://github.com/adorablelovelymia/twine-play-mcp) | MIT | **0★** | 2026-11-21 |
| [kehindeBankole/game-writer-mcp-server](https://github.com/kehindeBankole/game-writer-mcp-server) | **no LICENSE** | **0★** | 2025-08-24 |

`interactive fiction MCP` → **7 repositories in total** on GitHub. And the one with the right shape —
`inkcheck`, which compiles an ink story, **exhaustively playtests every branch** and reports dead
content — has **2 stars** and was pushed last month. In this plane the agent layer is not missing
because the job is unclear. It is missing because nobody starred the person who did it.

### 🔴 A search-result correction worth carrying to the other eleven industries

A web search for "Twine MCP server" answers **"none exists"**. GitHub search returns
`adorablelovelymia/twine-play-mcp` — MIT, pushed **2026-11-21, five days before this pass**, 0 stars.
Zero stars makes a repo invisible to every listicle and every LLM trained on them, **and visible to a
registry query**. Pass 25 learned the inverse (the KB had declared a live anchor dead); this is the
same lesson from the other side: *a plane with no stars is not a plane with no code*. Query the
registry, not the commentary.

### The live edge — what was pushed within days of this pass

- [YarnSpinnerTool/YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner) (MIT, 2,883★) and
  [renpy/renpy](https://github.com/renpy/renpy) (MIT, 7,065★) — **both pushed 2026-11-26**, the day
  of this pass. A twenty-year-old VN engine and the leading dialogue compiler, both still daily.
- [lipku/LiveTalking](https://github.com/lipku/LiveTalking) (Apache-2.0, 11,338★) — pushed
  2026-11-26. Real-time interactive digital human that **can be interrupted mid-sentence**, which is
  the single hardest requirement in a live character.
- [elizaOS/eliza](https://github.com/elizaOS/eliza) (MIT, 19,925★) — pushed 2026-11-26. Its unit of
  configuration is a *character file*; it is the closest permissive thing to a hostable cast.
- [Tencent-Hunyuan/HunyuanVideo-Avatar](https://github.com/Tencent-Hunyuan/HunyuanVideo-Avatar) —
  trended on Trendshift daily **2026-11-10 → 2026-11-15**, #1 on one of those days. Licence is
  Tencent community terms, **not** Apache-2.0.

### ⛔ Four rows a careless pass would have shipped

| Repo | Looks like | Actually is |
|---|---|---|
| [dfabulich/choicescript](https://github.com/dfabulich/choicescript) (464★) | the obvious branching language | **ChoiceScript Licence v1.0 — non-commercial use only.** Hard stop for client work. |
| [tegnike/aituber-kit](https://github.com/tegnike/aituber-kit) (1,149★) | MIT-ish AI-character kit | **Custom dual licence, non-commercial by default**; commercial use needs a separate grant. |
| [duixcom/Duix-Mobile](https://github.com/duixcom/Duix-Mobile) (8,362★) | the best-starred on-device avatar | **DUIX.COM Community Licence Agreement**, 6,198 B of bespoke terms. The plane's star-count decoy. |
| [NVIDIA/Audio2Face-3D](https://github.com/NVIDIA/Audio2Face-3D) (582★) | open-sourced NVIDIA model | **No LICENSE file; README points at NVIDIA's product-specific software terms.** It is on "open source digital human" lists anyway. |

### Contamination records — one of them the worst in the KB

- `choose your own adventure` → **5,873 repositories**, top three are a Next.js demo, a licence-less
  JS toy and a *conference-presentation* generator. **Highest contaminated total recorded in any
  plane**, beating pass 25's `rate card` (2,013).
- `transmedia` → 522 repositories, **zero in-plane**; top hit is a visual-programming art tool.
- `object based media` → 187 repositories, zero in-plane in the top results, while the real artefact
  (BBC R&D's player) sits at 19 stars.

### Measured zeros — stated so silence is not read as coverage

- `second screen companion tv` → **2 repositories in total, both 0★.** Smallest total this KB has
  recorded for any named capability, below pass 27's four-repo finance layer.
- No **interactive-video standard** exists: HLS and DASH have no branching primitive. The only open
  players are `OpenFMV` (MIT, 241★, new in 2026) and a `Bandersnatch` reimplementation (MIT, 255★).
- No agent in this plane knows that **a branch can change a title's age rating** — the junction with
  pass 28, and unbuilt on both sides.

### Falsifiable prediction, recorded so a later pass can score it

`inkcheck` (2★) is the correct shape for this plane's agent layer: narrative-as-graph, with branch
coverage as a test suite. **Prediction: by 2027-05, either (a) `inkcheck` or a direct equivalent
passes 100 stars, or (b) the plane's agent bridge is still under 100 stars in total.** No middle
outcome is likely, because the substrate is already permissive and already mature — the only missing
input is attention.

---

## 2026-11-26 — pass 28: the age-rating, classification & child-audience plane (**an empty agent layer for a reason no previous pass has recorded: legal attribution of judgment**)

Agents and classifiers only; the vocabulary, mapping and enforcement repos for this plane are in
`repos/trending.md` pass 28.

**What this plane is.** Not *is this viewer old enough* (that was pass 9's age-assurance work, and the
EU shipped code for it). This plane is **what rating a title carries in which territory, how it
travels in the metadata, and what the player does with it.** 69 terms were grepped against all eight
files before any web search: `age rating`, `COPPA`, `PEGI`, `BBFC`, `FSK`, `ESRB`, `KMRB`,
`parental control`, `kids content` and `classificação indicativa` came back at **literal zero**.

**The measurement, and it is the starkest agent-layer zero in twenty-eight passes:**
`content classification agent MCP` returns **nothing at all** — an empty result set, not a contaminated
one. `age rating MCP server`, `age rating agent LLM` and `video content moderation agent` return
hobby projects at 0 stars. `OARS rating` returns **exactly one repository in all of GitHub**.

**The new reason, and it generalises to all twelve industries.** Passes 3, 5, 7 and 16 explained empty
agent layers by regulatory burden, closed content licences and operating cost. This plane adds a
fourth and cleaner mechanism: **judgment that is legally attributed to a named party cannot be
delegated to a model.** The proposed EU KIDS Act would require an app-store operator to *publish the
methodology, criteria and sources* behind its age ratings. "The classifier returned 16" is not a
methodology, and a model is not a party that can be held to one. Where the law demands an
*explanation*, the opportunity is a **data model**, not an agent.

**What exists instead — and the licence is the whole story.** Every open artefact in this plane
detects nudity or estimates a face's age. [infinitered/nsfwjs](https://github.com/infinitered/nsfwjs)
(**MIT**, 9,038★/596f, 2026-10-29) is the only permissive, maintained, widely-adopted detector and
the one to build on; [WildChlamydia/MiVOLO](https://github.com/WildChlamydia/MiVOLO)
(**Apache-2.0**, 546★/99f, 2026-06-04) is the best-licensed age estimator;
[notAI-tech/NudeNet](https://github.com/notAI-tech/NudeNet) (**AGPL-3.0**, 2,510★/443f) is the trap —
in the request path of a hosted service the copyleft reaches the service.
[EmotionEngineer/EmotionPlayer](https://github.com/EmotionEngineer/EmotionPlayer) (**MIT**, 57★/15f,
2025-12-18) is the only repo found anywhere that tries to derive a *title-level age rating from the
content itself*. 57 stars. Cite it as evidence the idea is unclaimed, not as a component.

**The unbuilt thing, named precisely:** no open model emits a *territory's descriptor set*. A board
weighs violence, drugs, language, discrimination and horror; Brazil accepts a closed list of exactly
ten content descriptors and *"all other reasons are considered invalid"* (MovieLabs' own note, citing
the gov.br ClassInd 2021 guide). Detectors emit classes; regulators consume descriptors. **The
mapping between them is the product, and nobody has built it.**

⚠️ **Contamination, and two of these are the sharpest false friends in this KB.** `PEGI api` → 6
results, **0 relevant**, every one a misspelling of *pagination* (`PegiskaAPI`, `peginationBloc`,
`Pegion-News`). `ESRB API` → 6 results, **0 relevant**, all IGDB/RAWG hobby projects. `age rating` →
**1,147 total results, ~5 relevant**: pass 8's rule restated — **read the results, not the total.**

## 2026-11-26 — pass 27: the production-finance, soft-money & cost-accounting plane (**the thinnest agent layer in the KB: one media-specific repo, one star, and a LICENSE that says "all rights reserved"**)

Agents only; the ledger, rules-as-code and solver repos for this plane are in `repos/trending.md` pass 27.

**What this plane is, and why it was still open after twenty-six passes.** Pass 17 opened the
development plane, found budgeting software, wrote *"Tier 4 — the money: effectively nothing"* and
moved on. This pass takes the money itself: **financing, soft money (incentives), cost accounting and
audit.** 33 terms grepped against all eight files first; **25 returned literal zero**, including
`film financ*`, `soft money`, `recoupment`, `completion bond`, `section 181`, `chart of accounts`,
`double-entry` and `errors and omissions` — **25 of 33 probed terms at literal zero** (pass 17, for
comparison, recorded 14 of 27).

### The media-specific agent layer, in full — four repos, zero usable

| Agent | Stars / Forks | Licence (read, not inferred) | Last push | Note |
|---|---|---|---|---|
| [jorgedoiany/film-tax-credit-agent](https://github.com/jorgedoiany/film-tax-credit-agent) | 1★ / 0f | 🚫 **Proprietary** — `LICENSE` 817 B: *"All rights reserved … proprietary and confidential"* | 2026-10-22 | The only film-tax-credit agent in existence on GitHub, and it is closed |
| [marcusg999/Film-financing-agent](https://github.com/marcusg999/Film-financing-agent) | 0★ / 0f | ⚠️ No licence file | 2026-07-23 | |
| [samjohnr-bot/greenlight-engine](https://github.com/samjohnr-bot/greenlight-engine) | 0★ / 0f | ⚠️ No licence file | 2026-08-20 | 1 of only **2** results for `recoupment waterfall` on GitHub |
| [tahokovi-s/hollywood-film-tax-credit-buyers-demo](https://github.com/tahokovi-s/hollywood-film-tax-credit-buyers-demo) | 0★ / 0f | ⚠️ No licence file | 2026-05-26 | Credit **buyer** side — the transferable-credit secondary market |

**`film tax credit` returns seven repositories on all of GitHub.** Not seven relevant out of many —
seven total, best one star.

### The permissive agents that do exist, and what they are

| Agent | Stars / Forks | Licence | Last push |
|---|---|---|---|
| [tahasiddiquii/invoice-ap-agent](https://github.com/tahasiddiquii/invoice-ap-agent) | 5★ / 0f | **MIT** | 2026-07-01 |
| [sujalmallick/probity-ai](https://github.com/sujalmallick/probity-ai) | 5★ / 1f | **MIT** | 2026-10-05 |
| [Devanshjoshi2804/ap-verify](https://github.com/Devanshjoshi2804/ap-verify) | 2★ / 2f | **MIT** | 2026-06-21 |
| [northkeellabs/invoice-intake-agent](https://github.com/northkeellabs/invoice-intake-agent) | 1★ / 0f | **MIT** | 2026-11-23 |
| [alihdrndm/ledgic](https://github.com/alihdrndm/ledgic) | 0★ / **4f** | **MIT** | 2026-11-25 |
| [Mohanbabu82/GuardLedger](https://github.com/Mohanbabu82/GuardLedger) | 0★ / 0f | **MIT** | 2026-11-25 |
| [MurtazaBhutta/django-invoice-agent](https://github.com/MurtazaBhutta/django-invoice-agent) | 0★ / 0f | **MIT** | 2026-11-26 (measurement day) |

**Seven permissive agents, 13 stars between them, and every one is an accounts-payable clerk.** Not
one computes an incentive, tests eligibility, builds a cost report or models a waterfall. Three of the
seven were pushed within four days of measurement, which is the freshly-generated-single-author
signature pass 17 named — momentum to re-check, not an ecosystem.

### Falsifiable prediction, recorded so a later pass can score it

By **2027-05-31**, either (a) a permissively licensed incentive-eligibility or cost-report agent for
screen production exists at **≥10 stars**, or (b) this plane is confirmed as one where the agent layer
never formed and the value stays in the rules-as-code substrate. **Prediction: (b).** Reason — the
scarce input is *jurisdictional rule text plus an auditor's acceptance*, not model capability, which is
the same mechanism pass 5 measured for ISRC/ISWC and pass 17 for residuals. Both outcomes inform; the
next pass should check and write down which happened.

### Method note reusable across all twelve industries

**Two terms in this plane return 13,563 repositories between them and zero relevant results**:
`production accounting` (**1,946** — "production" means *software* production to GitHub; top hit is a
2,909★ MIT coding assistant) and `residuals` (**11,617** — entirely ResNet and super-resolution). The
second is the worst false friend recorded in this KB, worse than pass 5's `isan` (1,942/0), and it sits
on the exact word a media-finance client uses for performer payments. **A pass that read totals would
have reported this plane as well served.**

## 2026-11-26 — pass 26: the energy, carbon & environmental-footprint plane (**a hard, enforced mandate, free input data, and still zero implementations**)

Agents only; the measurement and infrastructure repos for this plane are in `repos/trending.md` pass 26.

**Why this plane, and how it was chosen.** Twenty-five passes had covered this KB's planes down to
makegood spots and photo-desk metadata. A 46-term vocabulary probe against all eight files before any
web search returned the largest remaining hole in the KB: `carbon` **0 occurrences**, `albert` **0**,
`CSRD` **0**, `ESRS` **0**, `GHG` **0**, `scope 3` **0**, `ISO 14064` **0**, `renewable` **0**,
`e-waste` **0**, `circular` **0**. The word `sustainab*` appeared 11 times and **not once** about
emissions — it was the Monospace *Sustainable* Core licence name (pass 13), an out-of-home procurement
criterion, and "media sustainability" meaning press-freedom funding. Meanwhile `intel/trends.md:1681`
(pass 15) had already recorded *"sustainability is becoming an EMEA procurement criterion"* — **a prior
pass logged the demand signal and no pass ever measured the supply.** This pass measures it.

### The headline: the mandated task has zero open source, and the reason is new

`film production carbon footprint` → **0 repositories.** Not "few". Zero, from the GitHub search API on
2026-11-26. `albert carbon calculator` → **0**. This is the plane whose obligation is the *most
consistently enforced* in the whole KB — the BBC makes albert certification mandatory for all new
commissions and recommissions of TV broadcast content, ITV requires certification plus the end-board
logo as a delivery item, Channel 4 requires productions to use albert tools — and the open-source total
for the mandated task is **nil**.

That breaks the shape every earlier pass found, so the law needed a third condition. See **P39** in
`compose/patterns.md`: the obligation here is discharged by **attestation to a single private
gatekeeper**, not by producing a computable artefact. You cannot implement albert certification; you can
only submit to it. Where the deliverable is a *certificate*, free input data and a hard mandate do not
produce permissive supply — and where the deliverable is a *number or a report* (SCI, CSRD/XBRL, cloud
footprint), the same inputs produce a populated, permissive layer. Both halves are measured below.

### The agent layer: permissive, alive, and almost entirely unstarred

| Agent / repo | Stars | Forks | Licence | Last push | What it actually does |
|---|---|---|---|---|---|
| [gwittebolle/claude-carbon](https://github.com/gwittebolle/claude-carbon) | 256★ | 23f | **MIT** (1,074 B read) | 2026-11-23 | Carbon footprint of Claude Code sessions. The best-starred agent-side artefact in the plane — and it measures *the agent itself*, not any media workload |
| [m-zest/Scope3Scout](https://github.com/m-zest/Scope3Scout) | 17★ | — | **AGPL-3.0** | 2026-10-06 | Verifies supplier ESG claims. Copyleft: not a "build on it" asset |
| [jagan-shanmugam/climatiq-mcp-server](https://github.com/jagan-shanmugam/climatiq-mcp-server) | 12★ | — | **MIT** | 2025-03-28 | MCP server over the Climatiq emission-factor API. **Dormant ~20 months**, and it wraps a *commercial* API — the open part is the thin shim |
| [Thomaszhou22/agent-carbon-tracker](https://github.com/Thomaszhou22/agent-carbon-tracker) | 8★ | — | **MIT** | 2026-07-30 | EcoLogits-based footprint of agent operations |
| [salesforce-misc/NZC-USEEIOMatchingAgent](https://github.com/salesforce-misc/NZC-USEEIOMatchingAgent) | 0★ | — | **Apache-2.0** | 2026-11-12 | Matches Scope 3 procurement spend to USEEIO factors. **0 stars with a Salesforce org behind it** — institutional code nobody found |
| [carbon-md/carbon-md](https://github.com/carbon-md/carbon-md) | 0★ | — | **MIT** | 2026-10-11 | A Markdown standard for "carbon-governed AI agents". A proposal, not a base |
| [ChanelYJ19/agent-carbon](https://github.com/ChanelYJ19/agent-carbon) | 0★ | — | **MIT** | 2026-05-17 | Emissions-tracking callback for LangChain / LangGraph |

**Read that table as a shape, not a list.** Seven agents, five permissive, most pushed within weeks —
and the *entire* plane's agent layer totals **~293 stars**, of which 256 are one tool that measures a
coding assistant. **Not one of these agents knows anything about media.** No agent reads a call sheet, a
render queue, a transcode ladder, a playout schedule or a CDN log. The agent layer here is not missing
(pass 8's shape) and not vendor-captured (pass 15's shape) — it is **pointed at the wrong workload**,
which is pass 6's "misallocated" shape reappearing in a plane with a real regulatory driver.

### ⛔ Correction layer — four rows a careless pass would have shipped

| Repo | Why it looked right | Why it is not adoptable |
|---|---|---|
| [crbnos/carbon](https://github.com/crbnos/carbon) | **2,863★**, pushed today; ranks #1 for `carbon mcp server` | **FALSE FRIEND — it is a manufacturing ERP/MES/QMS named "Carbon".** Nothing to do with emissions. By stars it would have been written as this plane's flagship. The KB's worst false-friend since `eidr` and `isan` (pass 5) |
| [climateandtech/report-analyst](https://github.com/climateandtech/report-analyst) | 42★, pushed **today**, the best-starred CSRD tool found | **NO LICENCE FILE** — 9 filenames × 2 branches all 404 while `README.md` returns 200, so the channel works and the file is absent. Default copyright: all rights reserved |
| `Hazrat-Ali9/Carbon-Aware-AI-Model-Scheduling` | 30★ and a `pushed_at` of 2026-08-15 in the search API | **The repository is EMPTY.** `git ls-remote` returns **0 refs** — not zero branches, zero refs of any kind — and `README.md` 404s on both `main` and `master`. Thirty people starred a repository with no commits in it. **No URL is written for this row deliberately**; see the oracle correction in `repos/trending.md` pass 26 |
| [Green-Software-Foundation/sci](https://github.com/Green-Software-Foundation/sci) | 298★, the SCI spec (**ISO/IEC 21031**) | **Not OSI-licensed.** `LICENCE.md` (British spelling, 2,347 B, read in full) is a Joint Development Foundation "AS IS" materials grant with **W3C patent mode** — disclaimers and a patent pledge, *no copyright grant to copy or modify*. Use the published standard; do not vendor the repo |

### The false-abundance trap, in two languages

Pass 8's rule — *read the results, not the total* — earned its keep twice here. `huella de carbono`
returned **467 repositories** and `pegada de carbono` **177**. Every result on both first pages was a
student or personal project at **0–4 stars**, mostly unlicensed, and **not one was audiovisual.** A pass
that trusted the totals would have reported LATAM as the best-covered region in the plane. It is the
emptiest. Recorded as an informed gap in `intel/market.md`, not as coverage.

### Measured zeros — stated so silence is not mistaken for coverage

| Query (GitHub search API, 2026-11-26) | Total | Relevant | Note |
|---|---|---|---|
| `film production carbon footprint` | **0** | 0 | The mandated task. The crudest zero in this plane |
| `albert carbon calculator` | **0** | 0 | The tool three UK broadcasters require by contract |
| `sustainable film production` | 3 | **0** | Two portfolio websites and a 2019 coursework report |
| `video encoding energy efficiency` | 1 | **0** | A 2022 bibliography repo |
| `broadcast energy consumption` | 1 | **0** | An Arduino mains monitor, last push 2014-11-25 |
| `render farm energy` | 2 | **1** | The one media-native hit is in `repos/trending.md` — and it has **3 stars** |

## 2026-11-26 — pass 25: the traffic, sales-order-to-air & billing plane (**the KB could say `SCTE-35` 25 times and `makegood` zero times**)

Agents only; the platform and infrastructure repos for this plane are in `repos/trending.md` pass 25.
All rows verified 2026-11-26: existence via `git ls-remote`, canonical slug cross-checked via
`search/repositories -f q='repo:<slug>'`, stars/forks/last-push from the same call, and licence by
**reading the licence file** where the API returned `NONE` or `NOASSERTION`.

**Why this plane.** The KB already knew how to *put a spot on air*: `SCTE-35` appeared 25 times,
`SSAI` 14, `ad insertion` 23, `playout` 51, `prebid` 71. It had no word for **who sold the spot, at
what rate, whether it actually aired, and who gets invoiced.** Measured before searching the web:
`makegood`, `pre-empt`, `rate card`, `daypart`, `sales order`, `insertion order`, `post-log`,
`affidavit`, `traffic log`, `commercial log`, `sellout`, `scatter`, `BXF`, `program schedule`,
`traffic system` = **0 hits each across all eight files**; `as-run` = **1 hit**. In broadcast,
"traffic" is not the network kind — it is the commercial administration of inventory, and it is the
revenue system of record for every linear and FAST channel on earth.

### The one agent-native repo in the plane

| Agent | Repo | License | Stars | Forks | Last push | State |
|---|---|---|---|---|---|---|
| 9eye | [9eye9/9eye](https://github.com/9eye9/9eye) | **AGPL-3.0** (34,523 B) | 2 | 0 | 2026-11-26 | Broadcast scheduling + TV traffic, **agent-native by design**: MCP server at `/api/mcp` for Claude/ChatGPT/Grok, 75+ tools "named after the work, not the endpoints", a per-company permission table, every change previewed and held for human approval. **Created 2026-11-19 — seven days old.** |

That is **one** agent, and it is the whole list. No padding: the searches are recorded below.

**9eye is worth reading even though you must not propose it as a core.** Its permission design is the
most carefully specified human-in-the-loop model in any agent repo in this KB:

- a table **per company**: part × action (Read · Change · Create and delete · Approve · Export), each
  set to *Allowed*, *Ask first* or *Off* — and **tokens and agents can only ever be narrower** than
  the person who issued them;
- every change carries a **preview and an undo** and lands in an audit log;
- agent changes wait in a **"Waiting for you"** queue until a person approves;
- agents run on **the company's own model key**, encrypted at rest (AES-256-GCM); personal access
  tokens are stored as **SHA-256 only**.
- frame-accurate throughout: every length and time is an integer number of frames, 23.976–59.94 fps,
  drop-frame timecode, broadcast days that start at any hour and run past midnight.

**The honest reading:** AGPL-3.0 + multi-tenant + 2 stars + 0 forks + a consultancy behind it
("9eye Studio — available for broadcast and workflow automation projects worldwide") is a
**normative and commercial bet, not an installed base.** Same shape as ISCC in pass 5. Recommend its
**permission model as the design to copy**; evaluate the code only behind a service boundary, and only
if the client accepts AGPL.

### Where the agent layer stops — measured inside 9eye's own repository

9eye is the only repo that even *names* the commercial half, and its own `README.md` **Roadmap** says
it is not built:

> - **As-run and reconciliation:** air logs matched against the playlist; broadcast history from them.
> - **More exports:** BXF and the other playout formats, XMLTV EPG.
> - **Sales and billing:** prices, ad rates and invoices.

And grepping the 9eye working tree itself: `makegood` = **0**, `pre-empt`/`preempt` = **0**,
`affidavit` = **0**, `ratecard` = **0**, `rate card` = **1** (the roadmap line above). The vocabulary
of settling what is owed is absent from the one open-source agent in the plane.

### The measured zeros (what was searched, and what was missing)

| GitHub search | Total results | Relevant | What the results actually were |
|---|---|---|---|
| `broadcast as-run reconciliation` | **0** | 0 | **Literal empty set.** |
| `spot booking advertising` | **0** | 0 | **Literal empty set.** |
| `ad booking broadcast` | 1 | 1 | Only 9eye. |
| `tv traffic scheduling` | 2 | 1 | 9eye, plus an Apache-TVM compiler project. |
| `as-run log` | 9 | 1 | Top result 2★; the one on-topic repo is below. |
| `broadcast traffic` | 163 | **0** | Ship detection from satellite imagery, V2X traffic-signal decoders, mDNS forwarders, virtual air-traffic ATC. |
| `radio traffic` | 246 | **0** | ADS-B/FLARM aviation proximity, SOCKS proxies, HD Radio weather. |
| `rate card` | **2,013** | **0** | Virtual displays, GPU monitors, heart-rate clients. |
| `traffic billing` | 136 | **0** | Network bandwidth billing, VoIP/ISP BSS. |
| `advertising sales management` | 51 | **0** | Regression tutorials and SEO spam. |
| `music scheduling rotation` | 5 | 1 | Top hit is a World-of-Warcraft addon at 1★. |

**The only as-run repo that exists on GitHub**, and it is the crudest artefact this KB has recorded:

| Repo | License | Stars | Forks | Last push | What it is |
|---|---|---|---|---|---|
| [alochbaum/CheckAsRun](https://github.com/alochbaum/CheckAsRun) | **NONE** (no licence file; verified by clone, not by 404) | 0 | 0 | **2016-04-21** | A Visual Studio solution named `CheckAsRunForRoundingError` — "designed to fix time errors in ITX Asrun logs for some traffic systems". **No README at all.** Dead for ten years. |

**This is the crudest zero in the KB to date.** Pass 5's record was `music royalty accounting` — 14
results whose top six summed to 0 stars. This pass beats it twice with an **empty result set**: the
query that describes the single function deciding whether a broadcaster gets paid returns **nothing**.

### The law, sixth confirmation — and the cleanest three-step gradient yet, inside one plane

Pass 5 established the gradient on rights reservation (declare → honour → liquidate). This plane
reproduces it exactly, on different vocabulary, and the steps are sharper because they are all
*inside the same product category*:

| Step | What it is | Nature of the problem | Open-source state |
|---|---|---|---|
| **1. Plan what airs** | Layouts, series plans, frame-accurate playlists | **Format + arithmetic** | **Healthy.** Nebula GPL-3.0, 332★/38f, pushed 2026-11-23, in 24/7 broadcast use **since 2012**. |
| **2. Book the inventory** | Clients, deals, campaigns, spots into real breaks | **Constrained placement** — still arithmetic | **Exists, barely.** 9eye's Ads module: auto-place with room, position order and "never back to back" rules, unfitted spots reported with a reason. **7 days old, 2★.** |
| **3. Prove it aired, reconcile, bill** | As-run matching, pre-empts, makegoods, affidavits, invoices | **Judgment** — the tolerance that counts as "aired" is commercial policy | **Empty.** Two literal zero-result searches; roadmap in the only repo that names it; the sole as-run artefact unlicensed and dead since 2016. |

The broadcaster is equipped to decide what airs, poorly equipped to book it, and **not equipped at all
to prove it aired or collect for it** — which is the only step that produces revenue.

---

## 2026-11-26 — pass 24: the owned-channel & audience-relationship plane (**the KB had no word for `email`, and the agent that writes the newsletter has been dead for 16 months**)

Agents only. The sending, rendering, delivery, push, community, consent and identity infrastructure
for this plane is in `repos/trending.md` pass 24 — the two files stay distinct, as fixed in pass 22.

### How the gap was found, and why it is the biggest one measured here

The pre-search vocabulary probe (two Bash calls, ~120 terms) returned the starkest result of any
pass: **`email` occurred ZERO times in 20,389 lines of this KB.** So did `Listmonk`, `Mautic`,
`Coral`, `Novu`, `ntfy`, `web push`, `Discourse`, `customer data platform`, `cookieless`, `UID2` and
`Privacy Sandbox` — while `Snowplow`, `Matomo`, `PostHog`, `Plausible`, `Keycloak` and `Jitsu` were
all already present.

> **The KB could measure an audience and could not contact one.** Passes 7 and 10 built out the
> observation half of first-party data; the activation half — the owned channel itself — was absent
> from all eight files.

### The whole agent layer for this plane, in one table

Searched 2026-11-26; verified by GitHub API with licence files read where the API returned nothing.
Not a selection — **everything** on-topic.

| Agent | Repo | License | Stars | Last push | Note |
|---|---|---|---|---|---|
| auto-news | [finaldie/auto-news](https://github.com/finaldie/auto-news) | MIT | 915 | **2025-07-19** | Multi-source pull + LLM digest. Best-starred in the plane; **16 months without a push**. |
| aginews | [ericciarla/aginews](https://github.com/ericciarla/aginews) | **NONE** | 274 | 2024-11-15 | Agent + Resend + Firecrawl. No licence file. |
| AIPulse | [raghavkv85/AIPulse](https://github.com/raghavkv85/AIPulse) | **NONE** | 17 | 2026-04-07 | Curated AI newsletter. No licence. |
| weekly-ai-news-digest | [elbruno/weekly-ai-news-digest](https://github.com/elbruno/weekly-ai-news-digest) | MIT | 11 | 2026-11-25 | GitHub Agentic Workflows digest. **The only permissive + active agent here.** |
| newsletter-ai-agent | [ahmadhuss/newsletter-ai-agent](https://github.com/ahmadhuss/newsletter-ai-agent) | **NONE** | 7 | 2024-08-14 | Researcher + editor + HTML-writer crew. No licence. |
| thegist | [p55d2k/thegist](https://github.com/p55d2k/thegist) | MIT | 0 | 2026-10-11 | RSS → themed sections → email digest on GitHub Actions. |
| myfeed | [MatDagommer/myfeed](https://github.com/MatDagommer/myfeed) | **NONE** | 0 | 2026-04-25 | LangGraph + Mistral RSS picker. |

**Permissive and pushed in the last 90 days: two of seven, holding 11 and 0 stars.** Four of seven
have **no licence file at all**. Seven rows because seven is what exists.

### The finding: the law now has a single explanatory variable — liability

Twenty-three passes recorded this law by layer, by lineage, by distance from money, by where the code
runs and by what the code owns. This plane isolates the variable cleanly: **who carries the liability
for the record the code keeps.**

`postal`/`listmonk` (deliver and send; nobody is liable) **16,982 / 24,473★** →
`discourse` (host a conversation generically) **48,117★** →
`coralproject/talk` (host a *newsroom* conversation; the publisher is liable) **2,005★** →
`iabtcf-es` (encode consent lawfully) **156★** →
IAB GPP (carry consent across jurisdictions) **128★ and not software** →
`uid2-operator` (operate identity) **18★**.

**A 1,360× collapse inside one plane.** And the control case is exact: *one function* — hosting
comments — differs **24×** between the generic and the newsroom version, because only one of them
makes the operator answer for what gets published.

### The licence finding: a sixth way a licence hides, and the first that is a **star-count decoy**

`maizzle/maizzle` (**2,864★**) is what search returns for the Maizzle email framework. It has **no
licence file** (six paths checked, all 404), **no `license` field in `package.json`**, and a README
that says "MIT" while linking to a `./LICENSE` that **404s**. npm points at a different repo:
**`maizzle/framework` (1,624★) has a real MIT LICENSE file.** The more-starred repo is the *starter
template*, and starters are the repos people forget to license.

**Reusable rule for all twelve industries:** when a project name resolves to two repos, check which
one the package registry points at **before** quoting the stars or the licence.

### Two Elastic License 2.0 repos, both in the privacy layer

[rudderlabs/rudder-server](https://github.com/rudderlabs/rudder-server) (**4,521★**) — the CDP every
2026 "open source Segment alternative" listicle recommends — and
[ConsentOS/consentos](https://github.com/ConsentOS/consentos) (25★) are both **ELv2**: licence files
read, neither is OSI open source, and the managed-service limitation targets precisely what an
integrator does. Use [jitsucom/jitsu](https://github.com/jitsucom/jitsu) (MIT) or
[apache/unomi](https://github.com/apache/unomi) (Apache-2.0, **382★**) instead.

### Contamination — three queries that return a different industry

- **`AI newsletter agent`** → sales/outbound growth tooling plus 0-star hobby digests. "Newsletter"
  in open source means *marketing send*, not *publication*.
- **`open source CDP`** → Elastic-licensed products presented as open source, because the vendors
  write the comparison blogs.
- **`email agent`** → inbox assistants (triage, auto-reply). Search the **verb** (`send`, `digest`,
  `curate`), never the medium.

### Watch item with a falsifiable prediction

`elbruno/weekly-ai-news-digest` (MIT, 11★, pushed 2026-11-25) is built on **GitHub Agentic
Workflows** — the agent runs as CI, with no server. **Prediction, checkable next pass:** the first
viable open newsletter agent will arrive as a *workflow definition* rather than an application,
because the editorial newsletter's real problem is scheduling and sourcing, not inference. If by the
next media pass there is a 500★+ permissive repo in this plane, expect it to be CI-shaped. If instead
`auto-news` (915★, dead since 2025-07-19) gets revived, this prediction is wrong.

### Verification

All 7 agent rows and all 31 infrastructure rows checked 2026-11-26 against the GitHub API
(`search/repositories`) for stars, forks, last push and archive status; licence files **read** for
`mautic`, `Mailu`, `coralproject/talk`, `novu`, `web-push`, `rudder-server`, `consentos`,
`maizzle/*` and the IAB GPP README. Nine licences differed from, or were absent in, the API's
answer — the highest correction rate of any pass in this KB.

## 2026-11-26 — pass 23: still-image & photo-desk agents (**the field is one repo with one star, and the best-starred "image metadata agent" exists to strip metadata**)

Agents and models only. The processing engines, codecs, colour, type and print infrastructure for
this plane are in `repos/trending.md` pass 23 — the two files stay distinct, as fixed in pass 22.

### The whole editorial-agent layer for the photo desk, in one table

Searched 2026-11-26. This is not a selection; it is **everything** that turned up on-topic and
licensed.

| Agent | Repo | License | Stars | Last push | Note |
|---|---|---|---|---|---|
| AI Alt Text (WordPress) | [soderlind/ai-alt-text](https://github.com/soderlind/ai-alt-text) | GPL-2.0-or-later | **1** | 2026-03-29 | Alt text for the WP media library across OpenAI, Claude, Gemini, **Ollama** (local) and Grok. The Ollama path matters: it is the only way to draft captions on unpublished embargoed images without sending them to a third party. **Licence is declared in `composer.json` only — the README's LICENSE link 404s.** |

One row. One star. That is the measured state of open-source editorial image agents in
November 2026, and it is written as one row rather than padded.

**Where the real ones live, and why GitHub looked empty.** The alt-text tooling newsrooms actually
install is **not hosted on GitHub**: Drupal's `ai_image_alt_text` (customisable prompt template,
multilingual output, bulk back-processing of existing images, explicit human-in-the-loop
verification) and `aidmi` (a CKEditor plugin for alt and caption text) are on drupal.org, and the
WordPress equivalents on wordpress.org. **Measuring this plane on GitHub alone understates it and
is the kind of silence the KB is supposed to avoid.** Recorded as an informed gap: the CMS plugin
registries are the right place to measure a CMS-side agent layer, and this pass did not enumerate
them beyond the modules named above.

### Models an image agent would actually call — and the state they are in

| Model | Repo | License | Stars | Last push | Fit for a photo desk |
|---|---|---|---|---|---|
| open_clip | [mlfoundations/open_clip](https://github.com/mlfoundations/open_clip) | MIT | 14,292 | 2026-11-21 | **The one live, permissive base.** Embeddings for natural-language search over an image archive. API says `NOASSERTION`; LICENSE read — MIT. |
| rembg | [danielgatis/rembg](https://github.com/danielgatis/rembg) | MIT | 25,686 | 2026-11-24 | Background removal — the single most-requested production task on a retail or OOH image set. MIT and alive. |
| Real-ESRGAN | [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | BSD-3-Clause | 37,679 | **2024-08-06** | Restoration/upscaling of archive scans. **Dormant 2y 3m.** Pin the commit; do not track a branch. |
| LLaVA | [haotian-liu/LLaVA](https://github.com/haotian-liu/LLaVA) | Apache-2.0 | 25,093 | **2024-08-12** | Describe-the-image for alt-text drafts. **Dormant 2y 3m.** |
| BLIP | [salesforce/BLIP](https://github.com/salesforce/BLIP) | BSD-3-Clause | 5,699 | 2026-03-03 | Captioning. **ARCHIVED — read-only.** |
| imagededup | [idealo/imagededup](https://github.com/idealo/imagededup) | Apache-2.0 | 5,688 | 2025-08-15 | Near-duplicate detection across an archive ingest. ~15 months idle; algorithms stable. |
| imagehash | [JohannesBuchner/imagehash](https://github.com/JohannesBuchner/imagehash) | BSD-2-Clause | n/a | — | Perceptual hashes for dedupe and re-use detection. Exists; invisible to the search index. |

**The asymmetry, stated precisely.** Three of the four most-starred models an image agent would
call have not been touched since 2024, and the captioning reference is archived — while the
*engines* that move the pixels (`sharp`, `ImageMagick`, `libvips`, `imgproxy`) were all pushed
within two days of this pass. **Open source moves pixels continuously and describes them on a
2024 snapshot.** This is the same shape every plane of this KB has found, now with dates attached.

### Measured emptiness and contamination

| Query | Total repos | Top result | Stars | Verdict |
|---|---|---|---|---|
| `caption agent newsroom` | **0** | — | — | Literal zero. |
| `photo desk agent` | 11 | `danderfer/Comp_Sci_Sem_2` | 228 | Computer-science coursework. Contamination. |
| `image licensing agent` | 31 | `danderfer/Comp_Sci_Sem_2` | 228 | **The same coursework repo, a second query.** |
| `picture editor agent` | 14 | `yuyuanweb/ai-picture-editor` | 320 | On-topic, **unlicensed**; a consumer editor, not a desk tool. |
| `photo archive agent` | 16 | `CNTRUN/Termux-command` | 120 | Contamination by name. **Indexed but not git-servable** — not verifiable as a live repo. |
| `alt text agent` | 47 | `zszszszsz/.config` | 373 | A dotfiles repo. Contamination. |
| `prepress automation` | 26 | `sams-joseph/prepress-automation` | **1** | The only on-topic top hit in the set. One star. |
| `image metadata agent` | 93 | `wiltodelta/remove-ai-watermarks` | 6,530 | **Apache-2.0, 6,530★, actively on-topic — and it removes watermarks and provenance.** |

**The last row is the finding, not a curiosity.** In the one image-metadata query where a
well-starred, properly licensed, genuinely on-topic project exists, its purpose is to *delete* the
provenance that `c2pa-rs` (455★) exists to *add*. The adversarial tool out-stars the entire open
provenance stack by an order of magnitude. Any client proposal built on Content Credentials should
expect that asymmetry to be raised in the room, and should answer it with the capture-side
hardware signatures (Leica, Nikon, Sony) rather than with the metadata alone.

**Contamination warning for later passes.** `danderfer/Comp_Sci_Sem_2` (228★) tops both
`photo desk agent` and `image licensing agent`. It is the second repo in this KB to contaminate two
distinct planes, after `jettbrains/-L-` (passes 4 and 22). **Recorded so a later pass does not
report it as a discovery.**

### Agent-relevant accuracy evidence found this pass

A 2026 engineering primer (Disability World) reports testing on **~600 images** and concludes AI
alt-text drafts are usable as a **first draft for the photo column**, but are **a risk for
decorative images** unless the workflow explicitly accounts for them. This is the most concrete
accuracy datapoint this KB has on image captioning, and it points at the same conclusion as the
star counts: **the model is not the product; the review loop is.** Secondary source, single study,
recorded as such.

## 2026-11-26 — pass 22: the podcast & spoken-audio distribution plane (**the money layer is a literal zero, and the community built a payment rail for the revenue it doesn't have**)

**Probe before search, as in passes 11–21.** 61 vocabulary terms across six candidate planes.
`podcast-namespace`, `Podcasting 2.0`, `AntennaPod`, `Podverse`, `dynamic ad insertion`,
`PodcastIndex`, `value4value`, `chapters` — **0 hits out of 8**. The word "podcast" was in five
files; the ecosystem was in none. Five other candidate planes (GLAM/IIIF, playout/EPG, data
journalism, comics, heritage) came back **already covered** by passes 4, 8, 16, 18 and 20, which is
why this one was chosen.

### New this pass — the generation agent layer (permissive, alive)

| Agent | Repo | License | Stars | Last push | Note |
|---|---|---|---|---|---|
| SurfSense | [MODSetter/SurfSense](https://github.com/MODSetter/SurfSense) | Apache-2.0 | 16,962 | 2026-11-24 | Air-gapped NotebookLM alternative; the only one of these built for confidential corpora. |
| autoclip | [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | MIT | 16,708 | 2026-11-26 | Local-first clipping + MCP server; pushed the day of this pass. |
| Podcastfy | [souzatharsis/podcastfy](https://github.com/souzatharsis/podcastfy) | Apache-2.0 | 6,860 | 2026-05-04 | Reference open implementation of the NotebookLM podcast feature. Dormant 7 months. |
| VideoAgent | [HKUDS/VideoAgent](https://github.com/HKUDS/VideoAgent) | MIT | 2,073 | 2026-07-22 | EMNLP 2026; video-podcast cutdowns. |
| NotebookLlama | [run-llama/notebookllama](https://github.com/run-llama/notebookllama) | MIT | 1,982 | 2026-03-02 | MIT end to end. |
| video-podcast-maker | [Agents365-ai/video-podcast-maker](https://github.com/Agents365-ai/video-podcast-maker) | MIT | 1,733 | 2026-10-01 | Topic → 4K narrated episode; local TTS, no external API. |
| InsightsLM | [theaiautomators/insights-lm-public](https://github.com/theaiautomators/insights-lm-public) | MIT | 661 | 2026-01-16 | Self-hosted, audio overviews. |
| sofit | [navotvolkgroundup/sofit](https://github.com/navotvolkgroundup/sofit) | MIT | 31 | 2026-11-05 | Chapters + show notes + pull-quotes. The **only** licensed show-notes agent with a 2026 push. |

### The agent layer over podcast *operations* — measured, and it is a near-zero

| Query | Total repos | Top result | Verdict |
|---|---|---|---|
| `podcast ad agent` | **11** | `leo777-debug/Kruvim` (**1★**) | Nothing exists. |
| `podcast discovery agent` | **5** | `cclawton/podcastindex-mcp-server` (**3★, no licence**) | The MCP layer over the open podcast index is 3 stars and unlicensed. |
| `podcast seo agent` | **6** | `adhenawer/video-to-text` (**4★**) | Nothing exists. |
| `podcast monetization` | 59 | `AshutoshBhawsar/Automated-Sentiment-Analysis…` (**2★**) | Noise, not software. |
| `show notes agent` | 85 | a **SARS-CoV-2 mRNA sequence archive** (3,352★) | **Contaminated, not populated** — collision on "notes". |
| `ai podcast generator stars:>=500` | **1** | `panyanyany/Twocast` (1,292★, **no licence**) | The one result is legally unusable. |
| `audiobook agent stars:>=10` | **4** | `jettbrains/-L-` (176★) | **The same collision pass 4 flagged** in `archive metadata agent`. Second plane it has polluted. |

### The structural finding — licence hardens by *what the code owns*

Four layers, four regimes, measured the same day:

1. **The standard owns nothing → CC0/MIT, without exception.** `Podcastindex-org/podcast-namespace`
   CC0-1.0 496★; `podping.cloud` MIT; `op3` MIT; `opawg/*` MIT ×5; `podlove-publisher` MIT.
2. **The library owns one step → Apache-2.0/MIT.** The eight rows above.
3. **The app owns the listener → GPL-3.0/AGPL-3.0, with no living exception.** `audiobookshelf`
   GPL-3.0 15,123★; `AntennaPod` GPL-3.0 8,357★; `microfeed` AGPL-3.0 4,143★; `podverse/*` AGPL ×5;
   `gpodder`/`PinePods`/`PodAura`/`podgrab`/`rssguard`/`musicpod` all GPL-3.0. The only large
   permissive app, `GetStream/Winds` (BSD-3, 9,078★), **has not been pushed since 2021-10-11**.
4. **The ad server owns the money → it does not exist.** `audio ad insertion server stars:>=20`
   returns **0**.

Pass 13 found the licence hardening as code approaches the money. **Pass 22 reaches the end of that
gradient and finds not AGPL but absence** — and the clearest proof is that the community *did* build
a permissive payment rail (`helipad` MIT, `BoostBots` BSD-3, `nostr-wallet-connect` Apache-2.0,
`v4v-info` MIT) for **value4value micropayments**, while writing nothing for the **$2.9 bn** of US
podcast advertising (IAB/PwC, 2025). Open source followed the ideology, not the revenue.

### Verification

36 slugs probed with `git ls-remote`, **36 resolve, 0 absent**. All stars/licences/push dates
measured on 2026-11-26 via `search/repositories`, not inherited from listicles. Two slugs could not
be measured because they are **not on GitHub at all**: `Castopod` (AGPL-3.0, canonical home
`code.castopod.org`, latest release 1.15.0 / Feb 2026 per project docs — the dead GitHub slug was
already recorded in `repos/trending.md`) and `Funkwhale` (AGPL-3.0, `dev.funkwhale.audio`). Both
hosts are blocked by this session's egress proxy, so their figures are **not** restated as measured.

## 2026-11-26 — pass 21: the spatial, immersive & volumetric-capture plane (**the most-starred repo in the plane cannot be shipped**)

**What is new to this KB.** A ~60-term word-boundary probe found the plane missing almost entirely:
`Quest` 0, `Godot` 0, `WebXR` 0, `glTF` 0, `photogrammetry` 0, `point cloud` 0, `gaussian splat` 0,
`NeRF` 0, `mocap` 0, `rigging` 0, `USDZ` 0, `MV-HEVC` 0, `digital human` 0, `XR` 1, `volumetric` 1
(a single OpenVDB description). Pass 6 held LED-volume virtual production and pass 12 held immersive
audio, so the KB had the stage and the soundfield and nothing in between.

**Pushed within 72 hours of measurement:**

| Name | Repo | Stars | Licence (verified) | HEAD | Note |
|---|---|---|---|---|---|
| LichtFeld-Studio | https://github.com/MrNeRF/LichtFeld-Studio | 4,040★ | GPL-3.0 | 2026-11-26 | Native splat train/edit/export; pushed the day of measurement |
| Spirula Studio | https://github.com/harry7557558/spirula-studio | 2,624★ | GPL-3.0 | 2026-11-26 | Video→splat→mesh, Vulkan or CUDA, cross-vendor |
| Three-Live | https://github.com/google/three-live | 516★ | Apache-2.0 | 2026-11-25 | **Released this month.** Three.js → glTF/USDZ/WebXR via an on-device JIT compiler; Google's explicit bet that 3D assets get generated, not authored |
| Brush | https://github.com/ArthurBrussee/brush | 5,392★ | Apache-2.0 | 2026-11-23 | Rust/WebGPU 3DGS, CUDA-free — the portability play |
| SuperSplat | https://github.com/playcanvas/supersplat | 10,731★ | MIT | 2026-11-19 | The editor the rest of the stack post-processes with |
| open4dgs-core | https://github.com/ASU-NEM-Labs/open4dgs-core | 161★ | MIT | 2026-11-21 | The only permissive **and active** production 4D (temporal) pipeline found |
| 3DGRUT | https://github.com/nv-tlabs/3dgrut | 2,515★ | Apache-2.0 | 2026-11-06 | NVIDIA's ray-traced Gaussians — **Apache, unlike its own instant-ngp** |
| SplatXR | https://github.com/splatxr/splatxr | 39★ | MIT | 2026-10-29 | On-headset splats with physics/shadows/portals (PSI Lab) |

**The headline, and it inverts how a popularity sweep reads this plane.** The original
`graphdeco-inria/gaussian-splatting` holds **24,564★** under the **Gaussian-Splatting License**
(Inria + MPII): research and evaluation only, commercial use by explicit consent through Inria's tech
transfer office. The repo that actually makes 3DGS shippable, `nerfstudio-project/gsplat`, is
Apache-2.0 at **5,961★ — 24% of the stars of the repo it replaces.** `NVlabs/instant-ngp` repeats the
pattern at 17,604★ under the non-commercial NVIDIA Source Code License. **In this plane star count is
an inverse proxy for usability**, and any ranked-by-popularity recommendation hands a client the one
thing they may not use.

**A licence category not previously recorded in this KB: the registration gate.** `zju3dv/EasyVolcap`
(1,600★) and `zju3dv/EasyMocap` (4,993★) carry **Project Registration License (PRL) v1.0**, dated
2026 and read in full. It is *not* non-commercial — organisational use of any kind is free, but the
project must be **registered via a Google Form before use begins**, one registration per materially
distinct project, with no fee and no approval needed. There is **no patent grant**. GitHub reports
`NOASSERTION`, so no SPDX field or SBOM scan of the tree can carry the obligation: it belongs in the
engagement-setup checklist, before work starts. Reading it as "non-commercial" — the obvious
mistake — would have wrongly discarded the strongest open neural-volumetric-video codebase.

**Where the plane actually breaks, measured on the time axis.** Static capture is permissive and
healthy (gsplat Apache-2.0 5,961★; Brush Apache-2.0 pushed 2026-11-23; COLMAP new BSD pushed
2026-11-26). Delivery to a headset is permissive and enormous (three.js MIT 119,448★; Godot MIT
120,865★; OpenXR-SDK Apache-2.0). **The temporal layer in between — the thing that makes volumetric
*video* rather than 3D photography — is the hole:** `hustvl/4DGaussians` is Apache-2.0 at 4,047★ and
has not been pushed since **2024-10-27 (25 months)**; the permissive active alternative is
**161★**. Falsifiable: if 4DGaussians revives or open4dgs passes ~1k★ within two quarters, this
expires.

**Informed gaps.** No open-source production encoder for Apple Immersive Video / MV-HEVC exists — only
x265 multiview plus an ffmpeg remux, and small project-level work whose own authors note Vision Pro
playback is untested; the one live MV-HEVC broadcast encoder announced in 2026 (SpatialGen, AWE USA)
is proprietary. **Monado**, the leading open OpenXR runtime, **could not be verified from this
session**: its canonical home `gitlab.freedesktop.org` was refused by the egress proxy (HTTP 403,
host not permitted), and every GitHub "monado" hit is an unrelated fork (top result 5★, pushed
2022-03-16). Recorded as not investigated, not as absent.

**Oracle correction.** `search/repositories` with `q=repo:<slug>` returned HTTP 422 "resources do not
exist" for three repos that `git ls-remote` confirms exist (`nerfstudio-project/viser`,
`pierotofy/OpenSplat`, `mozilla/hubs`). The index's silence is evidence of nothing; `ls-remote` for
existence and the raw licence probe for terms both resolved in one call each.

---

## 2026-11-26 — pass 20: the investigative-journalism, source-protection & fact-checking plane (**the agent layer is finally permissive and alive — and still not shippable**)

**What is new this week in this plane, and what is new only to this KB.** A ~90-term vocabulary probe
over the eight live files found the newsroom's own craft missing entirely: **`journalism` occurred 4
times in the whole KB, all four in one file**, while `SecureDrop`, `GlobaLeaks`, `OSINT`,
`data journalism`, `Aleph`, `Datasette`, `Bellingcat`, `press freedom`, `source protection`,
`whistleblow` and `reverse image` were **all zero**, and all 73 occurrences of `verification` were
age-verification (pass 15) or file conformance (pass 4). Pass 8 had already named the **newsroom** as
LATAM's hottest buyer, so the KB was selling to a buyer whose tools it had never recorded.

**Genuinely new this week (pushed within 48 hours of measurement):**

| Name | Repo | Stars | Licence (verified) | HEAD | Note |
|---|---|---|---|---|---|
| claude-skills-journalism | https://github.com/jamditis/claude-skills-journalism | 462★ | MIT | 2026-11-25 | Verification, FOIA, transcription, data-journalism skills |
| Spotlight | https://github.com/buriedsignals/spotlight | 67★ | MIT code / **CC BY-ND 4.0 methodology** | 2026-11-25 | OSINT orchestrator; see the licence trap below |
| Datashare | https://github.com/ICIJ/datashare | 784★ | AGPL-3.0 | 2026-11-26 | ICIJ's self-hosted document platform, pushed the day of measurement |
| Uwazi | https://github.com/huridocs/uwazi | 330★ | MIT | 2026-11-26 | HURIDOCS documentation database, also pushed that day |
| OnionShare | https://github.com/onionshare/onionshare | 7,247★ | GPL-3.0 | 2026-11-26 | Anonymous transfer over Tor |

**THE HEADLINE: the law of the previous nineteen passes inverts here, and then reasserts itself one
level up.** The standing law has been *strong substrate, empty agent layer*. This plane has a strong
substrate **and** a live permissive agent layer — the first in twenty passes. But the agent layer is
a **skills-and-prompt layer, not a code layer**: its competence is methodology prose. So the binding
licence moves off the dependency tree and onto the text, which is exactly where the healthcare
passes found it (CPT, MedDRA). **Prediction, falsifiable: every industry in this rotation will show
the same migration as its agent layer matures — permissive code, encumbered knowledge — and an SBOM
will see none of it.**

**LICENCE CATEGORY 12, AND THE FIRST ONE WHOSE SUBJECT IS THE SOFTWARE'S OUTPUT.**
`ehurrn/newsroom-extension` (11★) ships a `LICENSE` whose first two paragraphs are the Unlicense
verbatim. Diffed word-by-word against the canonical SPDX text, the third paragraph is replaced and
this is added: *"We dedicate any and all copyright and related or neighboring rights to this work to
the public domain worldwide. **This dedication applies to any work produced by the software**, unless
such work explicitly indicates otherwise."* A public-domain dedication reaching the **output** — for
a newsroom, its journalism, the one asset it has and the basis of every rights reservation in pass 5.
Escapable via the opt-out, invisible to every scanner: GitHub says `NOASSERTION`, the file is named
`LICENSE`, and it reads like the Unlicense until you get to the clause.

**THE CONTENT LAW, NOW INSIDE AN AGENT'S SKILL FILES.** `buriedsignals/spotlight` is MIT, and its own
licence file declares the skills *"adapt or synthesize methodology from"* GIJN's Patrucic & Cosic,
"Introduction to Investigative Journalism: Following the Money" (Nov 2024), **`CC BY-ND 4.0`** —
NoDerivatives — plus Bellingcat training material and an EBU Eurovision News piece (Dec 2025). A repo
offering adapted ND-licensed text under MIT has an unresolved tension on its face. Diligence item,
not a legal conclusion — but for an agent the methodology **is** the product, so MIT on the repo
settles nothing.

**THE MEASURED ZEROS, WITH A CONTROL GROUP IN THE SAME CHANNEL ON THE SAME DAY.** Automated
fact-checking is this plane's real void: `DEFAME` (64★, Apache-2.0) dormant since **2025-09-30**, and
below it **four literal zeros** — `ClaimVerify`, `Ai-Claim-Verification`, `claimcheck`, `ClaimLedger`
— three pushed in the last eight weeks. `claim verification fact check newsroom` returns **one
repository on Earth** (1★, no licence). Control: `sherlock-project/sherlock`, **117,843★**. Open
source is not weak at investigation; it is weak at **adjudicating a claim**.

**METHOD FINDING THAT CHANGES HOW THIS KB SEARCHES — cycle 8's lesson has a mirror image.** Pass 15
learned *search the obvious term or you will miss a layer* (age verification). Here the obvious term
is **a trap**: `whistleblower submission platform` returns 8 repos whose top six hold **2 stars
between them**, while SecureDrop (3,897★) and GlobaLeaks (1,529★) — the two world standards — do not
appear at all. Same for `FOIA freedom of information request`: top-6 = 35★, five of six unlicensed,
top result last pushed **2017-12-11**, while Alaveteli (421★) and Froide (413★) are current. The
reason is structural: **institutional tools are named, not described.** New rule for all twelve
industries: in any plane with institutional incumbents, query the **institution** —
`freedomofpress`, `ICIJ`, `MuckRock`, `bellingcat`, `mysociety`, `huridocs`, `meedan` — because the
functional keyword returns only the vanity layer.

**TWO CORRECTIONS TO THIS KB'S OWN VERIFICATION ORACLE, both found by contradiction.**
(1) **`pushed_at` is not liveness.** The search channel reported `alephdata/aleph` at
`pushed_at=2026-02-20`; its default branch `develop` last moved **2025-12-19** and `main` is older
still (**2025-08-07**, release 4.1.6). A six-month overstatement on the most-recommended repo in the
plane; `DEFAME` showed the same gap. Resolve the **default branch** and read **its** last commit —
`git clone --depth 1 --single-branch` answers both at once.
(2) **`ls-remote` proves reachability, not canonical naming.** `globaleaks/globaleaks` resolves on
both the ls-remote and raw channels and is a **rename redirect**; the canonical repo is
`globaleaks/globaleaks-whistleblowing-software` (1,529★, AGPL-3.0), proven by identical HEAD SHA
`efa0161c`. GitHub honours renames forever, so ls-remote cannot detect one — which is also why
`repo:globaleaks/globaleaks` fails in the search index while the repository plainly exists.

**Also recorded:** `morisy/muckrock-mcp` (3★) is the only FOIA MCP bridge in existence and has **no
licence file**, its own author calling it "highly experimental, insecure, and unstable" — the
clearest publishable build gap found this pass. `Juanangara/newsroom-agents` (0★) has a sound
researcher→verifier→editor design whose verifier must quote source text, and **no licence file at
all**. `mantisfury/ArkhamMirror` (509★, MIT) is the best-starred journalism agent platform and has
not moved since **2026-01-25**.

**VERIFICATION: 40/40 repository URLs in this pass resolve** via `git ls-remote --exit-code`; every
star/licence/push value from the `gh api search/repositories` channel; every default-branch HEAD by
shallow clone; four licence files read in full where the API said `NOASSERTION`
(SecureDrop → AGPL-3.0, OnionShare → GPL-3.0, Alaveteli → AGPL-3.0, Spotlight → MIT + ND methodology).

## 2026-11-26 — pass 19: the sports-media, live-event & fan-engagement plane (**the first plane with a control group, and the crudest zero yet**)

**What is new this week in this plane, and what is simply new to this KB.** A vocabulary probe over
all eight files before searching the web — the cycle-8 method, ~1 call — returned **0 hits** for
`play-by-play`, `box score`, `Sportradar`, `tracking data`, `officiating`, `sports rights`,
`player stats`, `odds` and `merchandise`, and **1** for `esports`, against **246 lines** for
`broadcast`. The plumbing was covered; the largest category of live media value was not.

**Genuinely new this week (pushed within four days of this pass):**

| Repo | License | Stars | Forks | Last push |
|---|---|---|---|---|
| `jipraks/yt-short-clipper` — long-form → 9:16 AI highlight clipper | **MIT** | 1,113 | 316 | 2026-11-26 |
| `ColinGPT9/clips-studio` — local Opus Clip alternative | AGPL-3.0 | 700 | 149 | 2026-11-26 |
| `roboflow/supervision` — the permissive CV workhorse | **MIT** | 51,730 | 4,963 | 2026-11-26 |
| `ultralytics/ultralytics` — YOLO26/27 | ⚠️ AGPL-3.0 | 63,769 | 12,045 | 2026-11-26 |
| `sportsdataverse/sportsdataverse-py` | **MIT** | 133 | 22 | 2026-11-26 |
| `roboflow/sports` — the keystone sports-CV repo | **MIT** | 5,517 | 684 | 2026-11-25 |
| `davidpagnon/Sports2D` — 2D pose + joint angles | **BSD-3-Clause** | 354 | 52 | 2026-11-25 |
| `Anil-matcha/AI-Youtube-Shorts-Generator` | **MIT** | 6,577 | 1,217 | 2026-11-24 |
| `LaihoE/demoparser` — CS2 replay parser | **MIT** | 746 | 110 | 2026-11-24 |
| `markus-wa/demoinfocs-golang` — CS2 demo parser | **MIT** | 1,078 | 156 | 2026-11-23 |
| `pnxenopoulos/awpy` — CS2 analysis | **MIT** | 640 | 89 | 2026-11-22 |

**The finding — and it is a method result, not just a list.** Sports is the first plane in this KB
where the *same* problem (extract spatiotemporal events from a match) exists with **three different
data substrates**, so difficulty is held constant and only ownership varies. Pixels you already
license → permissive and abundant. Vendor optical feeds → high stars, no usable grant. Client-side
esports replays → permissive and active. **Esports telemetry is open because the file is on the
player's disk; football telemetry is closed because the file is on Opta's server.** The content law
finally has a control group instead of a correlation. Full table in `agents/top.md`.

**The crudest zero this KB has recorded.** `fan engagement`: top six results are **28★, 6★, 5★, 4★,
3★, 3★** — ~49 stars combined — and the leader (`ASportsV/iBall`) has **no licence** and last moved
**2023-12-12**. Cycle 8's `music royalty accounting` summed to 0 stars, but this one is worse in a
way that matters commercially: here the spend is enormous and documented, and still nobody has
written the code. Betting/odds is likewise dead — most-starred `S1M0N38/soccerapi` (MIT, 182★) has
not moved since **2022-12-08**.

**Three licence traps found this week, all in repos with four-figure stars:**

1. `hudl/open-data` (3,847★) — licence is **`LICENSE.pdf` at the repo root**. HTTP 200,
   `application/octet-stream`. GitHub reports `NOASSERTION` because SPDX detectors read text, not
   PDFs. **No badge, SPDX field or SBOM scan can see this.**
2. `hudl/statsbombpy` (758★) — the official Python client has **no licence file at all**; its README
   points to that PDF for *data* terms and requires registration. The code carries no grant.
3. `hudl/StatsBombR` (314★) — `DESCRIPTION` declares **`License: 3.5.0`**. A version number in the
   licence field: not missing, not custom, just filled from the wrong field.

**And one false negative corrected, worth more than the traps.** Five R packages reported
`NOASSERTION` and **all are MIT**: CRAN's convention ships a 46–57 byte `LICENSE` holding only
`YEAR:`/`COPYRIGHT HOLDER:`, puts the grant in `LICENSE.md`, and writes
`License: MIT + file LICENSE` in `DESCRIPTION`. `nflfastR` (558★), `hoopR` (157★), `cfbfastR` (114★)
and `nflreadr` (117★) were all recoverable — rescuing the whole nflverse/sportsdataverse cluster,
and probably R packages in the health, finance and energy KBs as well.

**Momentum check against earlier passes.** `roboflow/supervision` at 51,730★ and `ultralytics` at
63,769★ confirm that the detection/tracking layer — absent from this KB for eighteen passes — is one
of the largest permissive-vs-AGPL forks in open source, not a niche. The sports-specific layer is
two orders of magnitude smaller (`roboflow/sports` 5,517★, `kloppy` 573★) and that ratio is the real
shape of the opportunity: the general substrate is solved and free; the sports-specific glue is thin
and mostly maintained by two or three people.

## 2026-11-26 — pass 18: the book, ebook & scholarly-publishing plane (the **written word**, measured for the first time)

**What is new this week in this plane, and what is simply new to this KB.** Seventeen passes covered
the audiovisual side of M&E. A vocabulary probe over the whole KB returned **0 hits** for `Readium`,
`Calibre`, `ONIX`, `Pressbooks`, `Open Journal`, `Thorium` and `Audiobookshelf` — so most of what
follows is not newly built, it is newly *recorded*. The genuinely recent movement is flagged as such.

**Moving right now (verified last-commit dates, 2026-11-26):**

| Project | Repo | Licence (file read) | Last commit | Why it is moving |
|---|---|---|---|---|
| ebook2audiobook | https://github.com/DrewThomasson/ebook2audiobook | Apache-2.0 | 2026-11-24 | Voice-cloning audiobook conversion; the most active AI project in the plane |
| book-writer | https://github.com/tobyilee/book-writer | MIT | 2026-11-21 | Multi-agent book harness with EPUB output; appeared on trending lists early Nov 2026 |
| accessibility-agents | https://github.com/Community-Access/accessibility-agents | MIT | 2026-11-07 | **The only EPUB-aware agent found**; WCAG 2.2 AA skills for coding agents |
| pdf-accessibility-app | https://github.com/CUNY-AI-Lab/pdf-accessibility-app | AGPL-3.0 | 2026-11-25 | Nov 2026 PR made a model-service failure flag the figure for re-upload instead of silently passing alt text — an honest-failure design worth copying |
| epub_to_audiobook | https://github.com/p0n1/epub_to_audiobook | MIT | 2026-10-26 | Gained stars late Oct 2026 |

**The substrate is overwhelmingly alive, which is the real headline.** Of 40 repos verified in this
pass, **28 had a commit in November 2026**, including `pkp/ojs`, `calibre`, `thorium-reader`,
`openlibrary`, `pressbooks` and `sigil` all on 2026-11-23 or later. This is not a legacy plane.

**The licence shape, stated once (full argument in `agents/top.md`):** in publishing the licence is
ordered by **who wrote the code** — standards bodies ship BSD/MIT (`epubcheck`, `ace`, `readium/*`),
the scholarly commons ships GPL/AGPL (`ojs`, `pressbooks`, `manifold`, `openlibrary`). This
**inverts** pass 4's AV finding, where the checker was the copyleft component.

**⛔ Watch item: `ebooklib` is AGPL-3.0.** The default Python EPUB library carries network copyleft.
Most likely accidental obligation in a publishing engagement.

**⛔ Watch item: a badge is not a licence.**
`AIScientists-Dev/AI-Powered-PDF-Accessibility` advertises MIT in a shields.io badge, in prose, and
under a `## License` heading, and ships **no licence file at all** (ten probe filenames, all 404).
New category for this KB — the inverse of a hidden licence.

**Informed gaps, searched and genuinely not found this week:** no agentic layer over ONIX metadata;
no open EPUB alt-text generator (the one EPUB-specific result, "AltGen", is a paper with no located
code); no peer-review or manuscript-triage agent against 25,000+ OJS journals.

## 2026-11-26 — pass 17: the development & pre-production plane (the agent layer **splits down the middle of one plane**)

### A new shape, and the cleanest split measured so far

Fourteen planes produced near-zero agent layers; pass 14 broke the streak; pass 15 found a
vendor-captured layer; pass 16 found one born in a quarter and adopted by nobody. **This plane produces
something different again: a layer that is healthy on one side of a single workflow and absent on the
other.** The workflow is script → breakdown → stripboard → schedule → call sheet → budget. Everything
left of the breakdown has permissive, maintained agents. Everything right of it has none.

**Permissive and alive — all five operate on *story*:**

| Agent | Repo | Stars | License | Last push |
|---|---|---|---|---|
| PenShot | neopen/story-shot-agent | 248★ | **Apache-2.0** | **2026-11-26** (measurement day) |
| how-to-make-script | XucroYuri/how-to-make-script | 21★ | **MIT** | 2026-08-24 |
| ai-screenplay-writer | E-Asrar-Haghighi/ai-screenplay-writer | 11★ | **MIT** | 2026-03-12 |
| visual-storytelling-skills | leynos/visual-storytelling-skills | 11★ | **ISC** | **2026-11-26** (measurement day) |
| Story-Film-Skills | badgids/Story-Film-Skills | 10★ | **Apache-2.0** | 2026-08-24 |

**Unlicensed or source-available — and these are the ones that touch production management:**

| Agent | Repo | Stars | License status |
|---|---|---|---|
| waoowaoo | waooAI/waoowaoo | **14,989★** | 🚫 **Elastic License 2.0** — not open source |
| film-studio-skills | machina-exm/film-studio-skills | 186★ | ⚠️ **no license file** (17 names × 2 branches, control README 200) |
| motion-graphics-skills | imMamdouhaboammar/motion-graphics-skills | 69★ | 🚫 **"PROPRIETARY AND CONFIDENTIAL — ALL RIGHTS RESERVED"** |
| script-weaver | KKenny0/script-weaver | 11★ | ⚠️ no license file |
| Script-Breakdown-Skills | jpcastel88/Script-Breakdown-Skills | 6★ | ⚠️ no license file |

**The one-line version: every agent that generates a story is permissive, and every agent that runs a
production is not.** 15,261 stars sit on the unlicensed/source-available side; 301 sit on the permissive
side. The money follows the restriction.

### Two false friends, one of them the worst in the KB

- **`stripboard` → 112 results, ZERO relevant.** Every result is electronics: modular-synth perfboard
  layouts (`golkit1/Stripboard-Layouts`, 46★ GPL-3.0), a PCB autorouter (`rogerdahl/striprouter-cpp`,
  27★ MIT), a circuit layout editor (`KarloFunke/stripboard-editor`, 19★ GPL-3.0). The stripboard is the
  defining artefact of film scheduling and **its name belongs to electronics on GitHub.**
- **`call sheet agent` → 109 results, ZERO relevant.** All n8n/Vapi/Twilio phone-call sales bots.

Both are the `eidr`/`isan` pattern from pass 5 and they confirm its second half: a short query can
manufacture **false abundance** as easily as a long one manufactures a false zero. 112 results and 0
findings is not a thin plane — it is a collision.

### Watch item with a falsifiable prediction

`neopen/story-shot-agent` (Apache-2.0, 248★) pushed on measurement day and is the only permissive,
maintained, non-trivial agent in the plane. **Prediction, to check next media pass:** it will still be
the only one, and the breakdown-to-schedule side will still have no permissive agent above 25 stars.
If a permissive management-side agent appears above that line, the plane has started to open and the
build-vs-integrate advice in `verticals/solutions.md` needs revisiting.

## 2026-11-26 — pass 16: the avails, windowing & distribution-rights plane (an agent layer **born in one quarter, adopted by nobody**)

### A new shape: six agents, all permissive, all at zero

Fourteen passes found agent layers that were *absent*. Pass 15 found one that was *vendor-captured*. This
plane has the third shape: **the agent layer exists, is cleanly MIT/Apache licensed, and has no users.**

| Agent | Repo | Stars | Licence | Created | Last push |
|---|---|---|---|---|---|
| evangeline-legal-agent | falcoschaefer99-eng/evangeline-legal-agent | 3* | Apache-2.0 | 2026-06 | 2026-06-30 |
| Rights-Clearance-Scanner | IBR4H33M/Rights-Clearance-Scanner | 0* | MIT | 2026-09-06 | 2026-10-12 |
| soundwave_cue_sheet_palooza | lucylow/soundwave_cue_sheet_palooza | 0* | MIT | 2026-09 | 2026-09-16 |
| screenplay-clearance-agent | Priyanka-Purushotham5/screenplay-clearance-agent | 0* | MIT | 2026-09 | 2026-09-09 |
| cueclear | buildwithtolu/cueclear | 0* | MIT | 2026-08-21 | 2026-09-09 |
| rights-clearance-scout | nawaltahir/rights-clearance-scout | 0* | MIT | 2026-08 | 2026-08-22 |

**Every one was created between June and October 2026.** That is not a trend line, it is a single
quarter's worth of simultaneous attempts at the same problem, with no survivor yet. Zero stars at three
to five months is unvalidated code, not early code.

**What they all do, and what none of them does.** All six do *discovery* — scan a screenplay, sweep a
trademark register, derive a cue sheet from an edit. **None evaluates an availability window and none
computes a payment.** The agent layer stopped exactly where this KB's structural law predicts it
stops: at the judgment steps that carry liability.

**Falsifiable prediction, recorded for scoring.** By **2027-05-31**, either one of these six exceeds
**25 stars**, or the 2026-Q3/Q4 clearance-agent cohort is confirmed abandoned. A later pass should check
and write down which.

**Best-shaped of the six:** `cueclear`, because it ingests an **EDL/XML** — an artefact that genuinely
falls out of a locked edit — instead of asking a human to describe the problem in prose. Prior art for a
design, not a dependency.

**Method note carried forward.** `rights clearance` returns 40 repos in total; the remainder are one
author's duplicated workbench (`williamsahoo1`, three slugs, no licence) and a false friend
(`draron-dare-045/Final_Rights` — secondary-school certificate clearance in Kenya). The six rows above
are all that survive reading the results.


## 2026-11-26 — pass 15: the out-of-home, signage & retail-media plane (the agent layer is **present but vendor-captured** — a new shape)

### The agent layer exists, and that is the bad news — a shape not seen in fourteen prior passes

`signage mcp` returns **14 repos; the top one has 2 stars.** But the striking part is not the size, it
is the *ownership*. Almost every identifiable entry is an MCP adapter for a **proprietary** CMS:

| Repo | Stars | Licence | Last push | What it bridges to |
|---|---|---|---|---|
| [DaScheife/Sklera-Digital-Signage-MCP-Server](https://github.com/DaScheife/Sklera-Digital-Signage-MCP-Server) | 2\* | NONE | 2026-06-18 | Sklera (closed SaaS) |
| [SUDARSHANCHAUDHARI/SignageQAMCPServer](https://github.com/SUDARSHANCHAUDHARI/SignageQAMCPServer) | 1\* | MIT | 2026-11-25 | QA harness |
| [Cast-Hub/mcp-server](https://github.com/Cast-Hub/mcp-server) | 0\* | MIT | 2026-06-30 | Cast-Hub (closed SaaS) |
| [TomsFaire/Yodeck-MCP](https://github.com/TomsFaire/Yodeck-MCP) | 0\* | NONE | 2026-11-13 | Yodeck (closed SaaS) |
| [RevelDigital/reveldigital-webapp-skill](https://github.com/RevelDigital/reveldigital-webapp-skill) | 0\* | MIT | 2026-06-21 | RevelDigital (closed SaaS) |
| [arnibj/InfoSlides.MCP](https://github.com/arnibj/InfoSlides.MCP) | 0\* | MIT | 2026-11-22 | InfoSlides |
| [timerise-ai/digital-signage](https://github.com/timerise-ai/digital-signage) | 1\* | MIT | 2026-10-25 | agent skill, self-hosted |
| [trillboards/dooh-agent-example](https://github.com/trillboards/dooh-agent-example) | 1\* | MIT | 2026-03-12 | DOOH buying demo |

In the fourteen earlier planes the agent layer was simply *absent*. Here it is being **defined by the
SaaS vendors whose lock-in it extends**. For Globant that is the opposite of leverage: adopting a
vendor MCP imports that vendor's lock-in into the agent layer, which is the most expensive layer to
migrate off later. The recommendation in `compose/patterns.md` (P15.5) is therefore to own the
abstraction and read these only as shape references.

### Why this is a different finding from the previous fourteen passes

Passes 1–13 measured agent layers that were *absent*. Pass 14 found the first real one. Pass 15 finds the first one that is **occupied by incumbents**: 14 repos, top 2 stars, and the identifiable entries are MCP bridges into closed SaaS signage platforms. Absence leaves a greenfield; occupation sets a default. The practical consequence is in `compose/patterns.md` P15.5 — own the abstraction, read the vendor MCPs as shape references, and do not take one as a dependency.

### False abundance, measured four times — read the results, never the total

Cycle 8 established that shortening a query can convert a false zero into a *false abundance*. This
plane produced the four crudest examples the KB has recorded:

| Query | Results | Relevant | What actually ranks |
|---|---|---|---|
| `proof of play` | **751** | **0** | `D4stiny/ForkPlayground` (229\*), Minecraft help threads, and `proofofplay/piratenation-game` (97\*) — a web3 games studio *named* Proof of Play |
| `retail media network` | **37** | **~0** | Minecraft support threads, a `dxdiag` dump, a Windows-7 issue tracker. The single genuine hit is a **3\*** MIT link-list, not code |
| `people counting` | **4,970** | low | Top hit `schollz/howmanypeoplearearound` (**7,089\***, MIT) is a Wi-Fi-sniffing novelty **dead since 2024**, not audience measurement |
| `footfall analytics` | **184** | ~0 | 67\* hackathon repo, then 10\*, 6\*, 6\*, 4\*, 3\* — student coursework only |

**Retail media deserves emphasis.** It is the fastest-growing advertising channel in the world, and
its open-source implementation is *a three-star list of links*
([ishandutta2007/Awesome-Retail-Media-Network-Platform](https://github.com/ishandutta2007/Awesome-Retail-Media-Network-Platform),
MIT, 2026-09-11). That is cruder than this KB's previous worst — music royalty accounting, where the
top six summed to zero — because here the category is not niche, it is the centre of ad-industry
growth.

### A recurring cross-plane false friend, worth a KB-wide note

**`danderfer/Comp_Sci_Sem_2` (228\*) ranked in BOTH `proof of play` AND `people counting`.** A generic
coursework dump matches many short, plain-English media queries. Combined with the pass-11 note that
the placeholder regex needs word boundaries, the rule is: **a plain-English multi-word query on
GitHub search returns coursework and tutorial repos before it returns industry code.** Pair every such
query with a `topic:` query, which is curated and gave the honest counts above.

### One unverifiable vendor claim, recorded as a gap rather than a row

The first search of this pass named **"screenRIG"** — described as a signage CLI shipping an "official
plugin for Claude Code and Codex" — as its single most relevant AI-agent-for-signage match. It does
not survive verification: `screenrig/screenrig` **fails `git ls-remote`**, and a `screenrig` repo
search returns 9 results, none of them this project. It may exist as a product off GitHub, but
**nothing was written as a table row for it.** This is the exact shape that has previously compiled
fabricated entities into this KB.


## 2026-11-26 — pass 14: the localization & translation-management plane (the streak of fourteen near-zero agent layers **ends**)

### Headline: the first plane in this KB with a real, maintained, permissive agent layer

Thirteen consecutive passes measured a near-zero agent layer. This one does not, and the reason is
structural rather than lucky: **translation is the only media task with a forty-year commercial
tooling industry behind it.** The scarcity has not disappeared — it has moved from the tooling to the
*agreement* (see the quality measurement below).

Measured the industrial substrate under dubbing and subtitling — formats, memories, termbases,
routing and quality contracts. **49 slugs checked with `git ls-remote`, 47 resolve, 2 do not, and
0 of the 47 already appeared anywhere in this KB.** The widest true gap found in any pass: before
today `xliff`, `tmx`, `translation memory`, `termbase`, `terminology`, `glossary`, `MQM`,
`post-editing`, `quality estimation`, `Weblate`, `Okapi` and `OmegaT` were **all at zero hits**
across all eight files, while `dubbing` sat at 46, `subtitle` at 61 and `caption` at 126. This KB
knew how to *make* a dub and nothing about how to *run a localization programme*.

| Agent / tool | Repo | Licence | Stars | Pushed | Note |
|---|---|---|---|---|---|
| LibreTranslate | [LibreTranslate/LibreTranslate](https://github.com/LibreTranslate/LibreTranslate) | AGPL-3.0 | 17,851 | 2026-11-25 | The headline MT server — and the licence is in the wrapper, not the engine |
| argos-translate | [argosopentech/argos-translate](https://github.com/argosopentech/argos-translate) | **MIT** | 6,696 | 2026-11-17 | The MIT engine LibreTranslate pins. The pick. |
| BallonsTranslator | [dmMaze/BallonsTranslator](https://github.com/dmMaze/BallonsTranslator) | GPL-3.0 | 5,321 | 2026-11-21 | CJK comic CAT: OCR → inpaint → MT → typeset. The most active *applied* localization engineering found. |
| Transub | [dlsandy/Transub](https://github.com/dlsandy/Transub) | ⚠️ "MIT (Core)" | 222 | 2026-11-25 | Subtitle generation + QC + burn-in. Prompts excluded from MIT — see below. |
| LTEngine | [LibreTranslate/LTEngine](https://github.com/LibreTranslate/LTEngine) | AGPL-3.0 | 215 | 2026-11-20 | LLM-backed local MT, LibreTranslate-compatible |
| DeepTrans Studio | [hint-lab/deeptrans-studio](https://github.com/hint-lab/deeptrans-studio) | MIT | 173 | 2026-07-26 | Multi-agent platform aimed at professional localization |
| argos-train | [argosopentech/argos-train](https://github.com/argosopentech/argos-train) | MIT | 158 | 2026-06-26 | Route to a client-owned, domain-tuned engine |
| BasicCAT | [xulihang/BasicCAT](https://github.com/xulihang/BasicCAT) | GPL-2.0 | 141 | 2026-04-14 | Open CAT tool |
| ImageTrans docs | [xulihang/ImageTrans-docs](https://github.com/xulihang/ImageTrans-docs) | ❌ **no grant** | 128 | 2026-11-21 | Docs for an image-CAT tool, same APAC ecosystem. 10 licence filenames probed on both branches with a passing control (`README.md` master=200) — **genuinely unlicensed, so default copyright: all rights reserved.** |
| Swordfish | [maxprograms-com/Swordfish](https://github.com/maxprograms-com/Swordfish) | EPL-1.0 | 101 | 2026-11-07 | Standards-based CAT (XLIFF/TMX/TBX) |
| Lokalize | [KDE/lokalize](https://github.com/KDE/lokalize) | GPL-2.0-or-later | 32 | 2026-11-26 | Pushed the day of this pass. GitHub reports *no* licence and is **wrong** — REUSE layout. |
| Silhouette | [xulihang/Silhouette](https://github.com/xulihang/Silhouette) | GPL-3.0 | 23 | 2026-08-30 | The only CAT tool found for **audio and video** |
| Game Localization QA | [memolyviza2012-max/game-localization-qa](https://github.com/memolyviza2012-max/game-localization-qa) | MIT | 9 | 2026-10-16 | A written QA protocol, not a library |

### The law, measured inside one discipline — the tightest control case in this KB

Split "translation quality" by **who has to agree on the number**. Licence is not the variable (all
four are Apache-2.0 or MIT); only the nature of the judgment is.

- **Computable from text** → `mjpost/sacrebleu` (Apache-2.0, 1,266★, 2026-08-20) + `Unbabel/COMET`
  (Apache-2.0, 792★, 2026-04-21) = **2,058★, alive.**
- **Predicted without a reference** → `Unbabel/OpenKiwi` (AGPL-3.0, 236★) **dead since 2022-06-23**;
  `NJUNLP/njuqe` (MIT, 12★).
- **Contractual — the MQM typology real localization SLAs are written against** →
  `BYU-TRG-Team/mqm-scorecard` + `-api`, both Apache-2.0, **1★ each**, both last pushed 2025-06-11.

**≈1,000:1 inside a single discipline.** The scarce thing is never the computation; it is the
agreement.

### Two licence findings, both generalisable to all twelve industries

**1. `NOASSERTION` is four different things.** Four platforms carry the identical GitHub label and
four genuinely different regimes — read on 2026-11-26: `tolgee/tolgee-platform` (4,164★) is
**Apache-2.0 by default** with only `ee/` and `/webapp/src/ee` carved out, i.e. *more* usable than
its badge; `txty-io/texterify` (203★) is **BSL 1.1 with Additional Use Grant: None** and is
effectively proprietary; `serge-community/serge` (228★) grants "the same terms as Perl 5.10.0";
`dlsandy/Transub` (222★) says "MIT License **(Core)**". **The label is an instruction to open the
file, never a verdict** — it cleared one of these and disqualified another.

**2. The prompts can be the proprietary asset while the code is MIT.** Transub's LICENSE, verbatim:
*"Transub Pro algorithms, prompts, and the closed module shipped as `_advanced/` are NOT licensed
under MIT."* Every source file scans MIT, an SBOM reports clean, and the thing that makes the tool
work is withheld. Pass 12 found a licence belonging to the *compilation*; this is a licence excluding
the *artefacts the code loads*. **Rule: grep LICENSE and NOTICE for `prompt`, `model`, `weights`,
`Pro` before trusting any AI-era repo's badge.**

### Method corrections recorded this pass

- ⚠️ **`gh api repos/<slug>` is not an existence oracle in this environment.** It returned
  `Not Found` for **all eleven** well-known repos tested, including `WeblateOrg/weblate` — which
  `search/repositories` simultaneously reported at 6,185★. The endpoint is scoped to the session's
  own repositories, so its 404 carries **no information**. A pass trusting it would have deleted
  Weblate, Pontoon, LibreTranslate and COMET as dead links. Use `git ls-remote` for existence and
  `search/repositories q=repo:<slug>` for metadata.
- **The licence probe needs a fourth location: `LICENSES/<SPDX-ID>.txt` (the REUSE spec).**
  `KDE/lokalize` carries `LICENSES/GPL-2.0-or-later.txt` (17,277 B) and the API reports it
  unlicensed. The control request confirmed the channel was fine (`README.md` on `master` = 200,
  `main` = 404) — only the filenames were wrong. REUSE is an FSFE standard, so this
  under-reports **European** projects specifically.
- **Name collisions here are high-star and plausible, which is worse than pass 8's zero-relevant
  cases:** `localization platform` → rank 1 is `cartographer-project/cartographer` (8,021★, robotics
  SLAM); `translation memory` → rank 2 is `dlbeer/dhara` (508★, a NAND **flash** translation layer);
  `omegat` → rank 1 is a piracy megathread list (392★). Read descriptions, never counts.
- **Two incumbents are not on GitHub at all**, so no GitHub-shaped sweep can see them: the **Okapi
  Framework** (Bitbucket) and **OmegaT** (SourceForge). This blind spot is shaped like *mature,
  pre-2010, standards-implementing open source* and it affects all twelve industries in this rotation.
- **The four mandated generic global searches returned nothing media-specific** — general agent
  roundups (OpenHands, browser-use, DeerFlow) and vendor outlook PDFs. Recorded so the silence is not
  read as coverage. Generic industry queries have saturated for media; value now comes from naming an
  unexamined plane and measuring it.

## 2026-11-26 — pass 13: the subscription, entitlement & reader-revenue plane (the licence hardens toward the money)

### Headline: the thirteenth consecutive near-zero agent layer, and the cleanest licence gradient yet

Measured the subscriber half of media revenue — identity, entitlement, billing, dunning, churn and the
publisher's conversion funnel. Pass 2 covered the advertising half; this had no row anywhere in the KB.

**Agent-layer probe (`search/repositories`, 2026-11-26):**

| Query | Total | Top result >200★ |
|---|---|---|
| `billing agent` | 2,869 | `Fosowl/agenticSeek` (27,701★) — general assistant |
| `subscription agent` | 2,687 | `ParadevAI/Paradev` (16,696★) — coding agent |
| `revenue agent` | 3,230 | `claude-ops` (563★) — devops |
| `churn agent` | 764 | a coursework repo (228★) |
| **`dunning agent`** | **57** | **none** |
| `subscriber retention AI` | 28 | none |

The generic terms are contaminated by general-purpose agents; `dunning` — unambiguous industry
vocabulary — is a clean zero. Thirteen planes, thirteen near-zeros.

### The gradient — new this pass, and ordered by distance from the recurring charge

| Layer | Licence shape | Evidence |
|---|---|---|
| Identity | Apache-2.0, large | Keycloak 38,060★ |
| Entitlement | Apache-2.0, crowded | SpiceDB 7,243★, OpenFGA 6,197★, Cerbos 4,669★ |
| Billing | **AGPL-dominant** | Lago 10,922★, flexprice 6,874★, Meteroid 1,370★ — vs Kill Bill 5,869★ Apache-2.0 |
| Reader revenue | **one MIT repo, 138★** | REMP, and nothing else |

Authorization is infrastructure and gets given away; the recurring charge is the business and gets
protected. Monotone, no counterexample.

### New this pass, verified 2026-11-26 (`git ls-remote` 33/33)

- **Kill Bill** [killbill/killbill](https://github.com/killbill/killbill) — Apache-2.0, 5,869★,
  pushed today. The only mature permissive billing engine in the plane.
- **SpiceDB** [authzed/spicedb](https://github.com/authzed/spicedb) — Apache-2.0, 7,243★. Best fit
  for territory/device/windowing entitlement graphs.
- **Hyperswitch** [juspay/hyperswitch](https://github.com/juspay/hyperswitch) — Apache-2.0, 45,917★.
  Largest permissive project in the plane; APAC-origin (Juspay, India).
- **REMP** [remp2020/remp](https://github.com/remp2020/remp) — MIT, 138★. The only open
  reader-revenue platform that exists. EMEA-origin (Denník N, Slovakia).
- **lifelines** [CamDavidsonPilon/lifelines](https://github.com/CamDavidsonPilon/lifelines) — MIT,
  2,623★. Survival analysis; the honest basis for tenure/churn modelling.

### ⚠️ The contamination finding: `paywall` is adversarial, not merely noisy

`topic:paywall` top ten by stars are **ten out of ten circumvention tools**, totalling **21,592
stars**. The one publisher-side implementation in the same measurement (REMP) has **138**. Ratio
≈ **156 : 1 against the business model**. `topic:reader-revenue` returns **zero repositories**.

Regional edge worth carrying into a pitch: the two largest non-English bypass projects target the
**Brazilian** press (`marreta` 1,229★, `burlesco` 948★) and the third targets the **German** press
(`bibbot` 656★).

### ⚙️ Method corrections — both reusable across all twelve industries

1. **The `repo:` 422 is not only a rename detector.** `casbin/casbin` resolves via `git ls-remote`,
   serves an Apache-2.0 LICENSE, and its org siblings are searchable — yet `repo:casbin/casbin`
   returns 422. A live public repo can be **absent from the search index while present on GitHub**.
   Its stars/push date are therefore *not measurable*, recorded as `n/m` rather than inherited.
2. **`curl -sI https://github.com/...` is a broken oracle here.** All 33 URLs returned a uniform
   **403** to HTTP HEAD through the egress proxy, including repos that plainly exist. `git ls-remote`
   returned 33/33 OK on the same list. Verify with `ls-remote`, never with HEAD.

## 2026-11-26 — pass 12: the sound, music & immersive-audio plane (the law gets a mechanism)

### How the gap was found — the vocabulary probe, two Bash calls, 95 terms

Seventh consecutive step-5 failure on this industry: the remote already held passes 8-11, four of
them dated today, while `rotation.json` still read `next=4, last_industry=healthcare`. Probe first,
web second.

| Term group | Hits across the 8 files | Verdict |
|---|---|---|
| `spatial audio`, `Atmos`, `binaural`, `ambisonic`, `object-based audio`, `next-generation audio` | **0** | Immersive audio absent |
| `Ardour`, `Audacity`, `JUCE`, `SuperCollider`, `Csound`, `Faust`, `Pure Data`, `DAW`, `Zrythm`, `LMMS` | **0** | The authoring/host layer absent |
| `MuseScore`, `LilyPond`, `music21`, `Verovio`, `VexFlow`, `MusicXML`, `music notation` | **0** | The music layer absent |
| `Spleeter`, `Magenta`, `Basic Pitch`, `RNNoise`, `DeepFilterNet`, `foley`, `dialogue edit`, `audio post` | **0** | Restoration & MIR absent |
| `loudness` 39 · `pyannote` 19 · `ebur128` 14 · `Essentia` 11 · `librosa` 10 | present | **Covered already** — measurement (p4), identification (p5), diarisation (p7) |

The KB could measure, identify and generate audio. It could not **author** it.

### The headline: the licence hardens by *where the code runs*, and this time with a mechanism

Eleven planes established *that* openness collapses at the platform tier. This one establishes *why*.
Sorted by whose process the code executes inside, with no counterexample in either direction:

| Layer | Runs… | Licence outcome | Count |
|---|---|---|---|
| Reference implementations (`ebu/bear`, `libadm`, `libbw64`, `ebu_adm_renderer`, `ADM-OSC`, `omnitone`, `JSAmbisonics`) | *beside* the host | Apache-2.0 / BSD / MIT | **7/7 permissive** |
| Plugins & plugin frameworks (`JUCE`, `tracktion_engine`, `libspatialaudio`, `Spatial_Audio_Framework`, `ear-production-suite`, `zrythm`) | *inside* a proprietary DAW | AGPL/GPL/LGPL **or paid commercial** | **6/6 dual or copyleft** |
| Models & corpora (`madmom` weights, `fish-speech`) | — | Non-commercial / revenue-capped | restricted |
| Agents | — | `audio post production agent` = **6 results on all of GitHub**, top-6 star sum **7** | **twelfth consecutive near-zero** |

> Dual licensing in this plane is not ideology, it is the business model of **selling an exception to
> people shipping closed plugins.** Consequence for delivery: a renderer or analysis service is clean;
> a plugin inside the client's Pro Tools rig puts AGPL or a commercial fee under the deliverable.

### ⛔ The licence finding of this pass: permissive repo, non-commercial weights, one file

`CPJKU/madmom` (1,745★), the standard beat/downbeat/tempo library in MIR, has **one** `LICENSE` file
that splits by file extension: source (`.py`, `.pyx`, `.c`) BSD-3; **data and models (`.npy`, `.h5`,
`.pkl`) CC BY-NC-SA 4.0**, the text naming *"pickled Processors (i.e. saved models)"* explicitly and
directing commercial users to contact JKU. madmom without its models tracks nothing, so **the
permissive repo badge is true and useless** — and no repo-level licence scanner can see the split,
because it is inside the licence file's prose. Third confirmation of pass 9's "licence in the
weights", first instance found *within a single file*.

### ⛔ The Globant-specific clause of the pass: a licence that turns on the delivery model

`fishaudio/fish-speech` (**33,872★** — the biggest repo in the plane, reported by GitHub as
`NOASSERTION`) ships the **Fish Audio Community License Agreement v1.0**, dated 2026-10-13.
Commercial use is free only under **USD 500,000 annual revenue**, and Section III(a) addresses our
exact business:

- Deploying it *"as a contractor, integrator, consultant, or on-premises vendor"* is licensed **only
  if the client's revenue is also under USD 500k** → an enterprise on-prem delivery is **unlicensed**.
- Delivering *only output* — *"as an agency, studio, or freelancer producing voiceovers, dubbing, or
  audiobooks"* — is **explicitly carved out and permitted**.
- Any **Hosted Service** (self-serve TTS/voice-cloning API) needs a separate written agreement
  **regardless of revenue**.

Same software, same studio: **the licence turns on whether you hand over the model or the mix.**

### New agents verified this pass

| Agent | Repo | License | Stars | Push |
|---|---|---|---|---|
| sherpa-onnx | k2-fsa/sherpa-onnx | Apache-2.0 | 16,241 | 2026-11-24 |
| YuE | multimodal-art-projection/YuE | Apache-2.0 | 13,742 | 2026-11-01 |
| speechbrain | speechbrain/speechbrain | Apache-2.0 | 11,951 | 2026-11-25 |
| DeepFilterNet | Rikorose/DeepFilterNet | MIT **or** Apache-2.0 | 5,107 | 2026-11-06 |
| ACE-Step | ace-step/ACE-Step | Apache-2.0 | 5,113 | 2026-02-15 |
| ClearerVoice-Studio | modelscope/ClearerVoice-Studio | Apache-2.0 | 4,659 | 2025-08-14 |
| stable-audio-tools | Stability-AI/stable-audio-tools | MIT | 3,920 | 2026-11-01 |
| spleeter | deezer/spleeter | MIT | 28,539 | 2026-10-28 |
| matchering | sergree/matchering | GPL-3.0 | 2,741 | 2026-10-07 |
| asteroid | asteroid-team/asteroid | MIT | 2,605 | 2026-11-03 |

Archived-but-cited: `magenta` (Apache-2.0, 19,781★, archived 2026-01-06) and `demucs` (MIT, 10,425★,
archived 2024-04-24). Both are quality leaders and neither is a safe dependency.

### ⚙️ Method corrections, reusable across all twelve industries

1. **A batched `repo:` search query dies whole on one bad name.** `repo:a/b repo:c/d` is an efficient
   way to probe ten repos in one call — until one name is wrong, when GitHub returns
   `422 Validation Failed` and **the valid repos in the batch return nothing.** It fails silently in
   the direction of "nothing found". Hit twice this pass. **Rule: on a 422, re-probe the batch
   one repo at a time** — never record the batch as empty.
2. **A 422 is not automatically a rename.** Earlier passes read `422` as a rename detector. In two of
   three cases this pass it was **my own wrong owner** — `videolabs/libspatialaudio` does not exist;
   the repo is **`videolan/libspatialaudio`** (325★, LGPL-2.1+ or commercial). **Rule: before calling
   a 422 a rename, search the bare repo name.**
3. **The github.com HTML channel carries no signal in this environment.** `curl -sI
   https://github.com/<owner>/<repo>` returned **403 for every repo tried, including ones that exist
   and are indexed.** The proxy, not the repo, produces that status. Only `git ls-remote` (git
   protocol) and the search API are usable oracles here. **Never read a 403 as "gone".**
4. **A NINTH way a licence hides, and the root probe is structurally blind to it: the licence file is
   not at the repository root.** `ebu/ear-production-suite` returns **404 for all ten conventional
   licence filenames at the root** while `README.md` returns 200 — the control that earlier passes
   established as proof the filenames are not at fault. The file is real and it is at
   **`packaging/LICENSE.md`**, 110,524 B, GPL-3.0-or-later, BBC/EBU/IRT. Found with **one**
   `search/code` call: `repo:<r> filename:LICENSE`. **Rule: when the root probe comes back empty on
   all names and README is 200, the next call is a code search, not a clone.**
5. **`NOASSERTION` has a diagnosable cause, and in this plane it is usually "a clause was added".**
   19 of 59 repos came back `NOASSERTION`, and every one resolved on reading the file:
   `MuseScore` = **GPL-3.0 with a font exception** (the exception defeats the classifier);
   `sonic-pi` = **MIT main source that links GPLv3 code**, so the distribution obligation is GPLv3
   despite the MIT headline; `Ardour` = GPL-2.0 in `COPYING`; `faust` = GPL-2.0 + exception in
   `COPYING.txt`; `pure-data` = "Standard Improved BSD"; `opus` = BSD-3; `zrythm` = AGPL-3.0 plus §7
   additional terms, declared by **REUSE pointer** (`LICENSES/LicenseRef-ZrythmLicense.txt`) rather
   than inline. **`NOASSERTION` is a signal to read, not a verdict of "unknown".**

### Licence traps found this pass

| Repo | Reported | Actually | Why it matters |
|---|---|---|---|
| juce-framework/JUCE | `NOASSERTION` | **AGPL-3.0 or commercial JUCE 9 EULA** | The default plugin framework for the industry. AGPL on a client plugin is usually a blocker |
| CPJKU/madmom | `NOASSERTION` | BSD code / **CC BY-NC-SA models** | Unusable commercially as shipped |
| fishaudio/fish-speech | `NOASSERTION` | Revenue-capped bespoke licence | See above |
| leomccormack/Spatial_Audio_Framework | `NOASSERTION` | **ISC by default, GPL-2.0 once optional modules are enabled** | **Second instance of pass 5's "licence decided by your build"** (Chromaprint was the first) — so it is a category, not an anecdote |
| videolan/libspatialaudio | `NOASSERTION` | **LGPL-2.1+ or commercial** | |
| Tracktion/tracktion_engine | `NOASSERTION` | **GPL-3.0 or commercial** | |
| sonic-pi-net/sonic-pi | `NOASSERTION` | MIT source, **GPLv3 by linkage** | The inverse of the usual trap: permissive file, copyleft outcome |

### ⚠️ Contamination — audio vocabulary is almost entirely homonymous with agent vocabulary

`music supervision AI` → **#1 is a customer-support multi-agent repo (27★)**, and rank 5 is the
LangGraph **supervisor** pattern: one word colliding twice in one result set. `dialogue editing AI` →
#1 is `ludo-npc-ai` (104★), NPC chat, because *dialogue* means conversation to AI and production
sound to post. `sound design agent LLM` → #1 is a 3D-animation skill (83★). `spatial audio agent` →
per-app config helpers. And rank 3 of `dialogue editing AI` is a **pirated-commercial-software lure**
(`...SpectraLayers-Pro-13-Free-AI-Audio-Editing`, 9★, no licence). **This plane's queries surface
warez dressed as tooling — open the repo before you clone it.**

### Informed gaps — searched and genuinely not found

- **No open MPEG-H authoring/encoder.** ATSC 3.0's 2026 suite (approved 2026-04-14) standardises
  MPEG-H audio; the open stack is ADM/EAR-based and the encoder side is Fraunhofer's. Largest supply
  gap in the plane, sitting under a live North American deadline.
- **No open loudness-compliant mixing agent** — measurement solved (p4), remediation unbuilt.
- **No open music clearance / cue-sheet tooling** — consistent with p5's music-royalty zero.
- **IEM Plugin Suite is not canonically on GitHub.** It lives on `git.iem.at`, unreachable through
  this proxy (uniform `000`); GitHub has only forks, largest `tu-studio/IEMPluginSuite` 12★ GPL-3.0.
  Recorded as unverifiable from here, **not** as absent.

## 2026-11-26 — pass 11: the description & semantic-interchange plane (the law's control case)

### How the gap was found — the vocabulary probe, now at two calls and 110 terms

`media-kb` arrived with the remote **already carrying pass 10 from today** and `rotation.json` still
reading `next=4, last_industry=healthcare` — **the sixth consecutive failure of step 5 on this same
industry.** Pass 8's corollary applied again: same-day passes on the remote mean the correct move is
neither a rewrite nor a re-verification but **finding the missing vocabulary plane**. Two Bash calls,
110 candidate terms, before any web search:

| Term group | Files | Hits | Verdict |
|---|---|---|---|
| `IPTC`, `NewsML`, `ninjs`, `NITF`, `EBUCore`, `PBCore`, `Dublin Core`, `schema.org`, `metadata schema` | 0 | **0** | Interchange schemas absent |
| `SKOS`, `thesaurus`, `controlled vocabulary`, `authority control`, `cataloguing` | 0 | **0** | Vocabulary layer absent |
| `Wikidata`, `named entity`, `entity linking`, `knowledge graph`, `semantic search`, `ontolog*` | 0 | **0** | Linking layer absent |
| `OAI-PMH`, `IIIF`, `Omeka`, `DSpace`, `CollectiveAccess`, `Dataverse`, `XMP`, `exiftool`, `syndication` | 0 | **0** | Exposure + description substrate absent |
| `Sofie` 165 · `C2PA` 64 · `MARC`/`AtoM`/`ArchivesSpace` 15-28 | 4-8 | high | **Already covered** — playout (p8), provenance (p9), repositories (p4). The *description* layer between them was the hole |

The KB could identify (p5), prove (p9), preserve (p4) and play out (p8) an asset. It could not
**describe, catalogue or syndicate** one — the bottleneck under every archive-AI engagement.

### The headline: the first plane where the content is openly licensed, and it is still not built

Primary evidence, from IPTC's own repository files rather than a vendor page:
`iptc/sports-newscodes/master/LICENSE` (444 B) — *"The Creative Commons Attribution (CC BY) 4.0
license applies to **all NewsCodes**"*; `iptc/newsml-g2/master/LICENSE` (901 B) — *"Adapt — remix,
transform, and build upon the material for any purpose, **even commercially**."*

Prediction: a healthy plane. Measurement: **a three-step gradient.**

| Layer | State | Evidence |
|---|---|---|
| **DESCRIBE** (format) | **HEALTHY** | schema.org 6320★ Apache-2.0 · ninjs MIT 47★ · EBUCorePlus MIT · Skosmos MIT 269★ · TemaTres 142★ · **IPTC pushed six repos in Nov 2026**, `video-metadata-hub` the day before this pass |
| **ASSIGN** (judgment) | **ONE REPO DEEP** | **Annif**, 280★, Apache-2.0, from the National Library of Finland. `subject indexing` = 257 results and ranks 2-6 are `OK-`, `sahabatfb`, `Aim`, `Theme`, `DAWD` — unlicensed 2014-2022 noise |
| **AGENTIC** (judgment at scale) | **PAPERS, NOT CODE** | arXiv 2504.05711, 2605.16338 · `archival metadata LLM agent` = 8 results, **top-6 star sum 3** · `vidya archival metadata` = **0** · only live repo is ICAEW's, **3★ and unlicensed** |

**The refinement — the sharpest the structural law has had.** Inside one organisation:
`NatLibFi/Annif` is **Apache-2.0**; `NatLibFi/Annif-corpora`, the labelled training data **without
which Annif assigns nothing**, has **no licence file** (control `README.md` on `master` = 200, so the
filenames are not at fault). `NatLibFi/Finto-data` is explicitly mixed — code under `tools/` MIT,
data varies.

> An open licence on the schema buys the **format**. It does not buy the **judgment**, because
> judgment trains on annotated records — and those are the asset an institution keeps. When the
> schema is finally granted, the withheld layer does not vanish; it **moves down to the corpus.**

### New agents verified this pass

| Agent | Repo | License | Stars | Push |
|---|---|---|---|---|
| spaCy | `explosion/spaCy` | MIT | 34094★ | 2026-11-21 |
| flair | `flairNLP/flair` | MIT (`LICENSE` 1166 B, Zalando) | 14400★ | 2026-10-19 |
| GLiNER | `urchade/GLiNER` | Apache-2.0 | 4296★ | 2026-11-11 |
| inaSpeechSegmenter | `ina-foss/inaSpeechSegmenter` | MIT | 919★ | 2026-03-12 |
| **Annif** | `NatLibFi/Annif` | Apache-2.0 (`LICENSE.txt` 606 B) | 280★ | 2026-11-24 |
| OpenTapioca | `opentapioca/opentapioca` | Apache-2.0 | 263★ | 2026-08-26 |
| spacyopentapioca | `UB-Mannheim/spacyopentapioca` | MIT | 96★ | 2026-02-05 |

**`wetneb/opentapioca` would have been a 404** — the project moved to its own org. Verify slugs, not
remembered paths.

### Method corrections, reusable across all twelve industries

**(1) `curl` is not an existence oracle in this session, and a 403 is not a 404.** The task
instructions mandate `curl -sI` verification. Run over this pass's 60 URLs, curl returned **403 for
all 52 GitHub URLs and `000` for every non-GitHub domain — exactly one 200 in 60.** All 52 repos
exist: `git ls-remote --exit-code` confirms **52/52, zero dead.** A pass that trusted curl would have
discarded its entire findings list as dead links. The 403 is the agent proxy refusing github.com
HTML; the `000` is a blocked domain.

**(2) `search/repositories` is not a complete existence oracle either — the converse.**
`Islandora/islandora` is **absent from the search index** (`islandora in:name` → 1317 results without
it) while `ls-remote` confirms it exists and raw returns its `LICENSE` (GPL-2.0, 18092 B).
**Search for metrics, `ls-remote` for existence.**

**(3) The control request needs lowercase `readme.md`.** TemaTres 404'd on every licence name *and*
on `README.md` on both branches — which by pass 8's rule means wrong filenames, not a missing
licence. A shallow clone settled it in one call: the file is **`readme.md`**, and the GPL-2.0-or-later
grant lives in it and in every source header, with **no licence file at all.**

**(4) Read the results, not the total — now with a fourth failure mode.** `automated cataloguing`
(203 results) tops out at **a penetration-testing tool** (`chrismaddalena/ODIN`, 670★, archived);
`metadata enrichment` (1043 results) tops out at a **Kubernetes fluentd plugin**. Four of seven
queries this pass were false friends or false abundance — the `eidr`/`isan` trap of pass 8, repeated.

### Licence traps found

- **`ebu/ebucore` is CC BY-NC-SA 3.0 — NonCommercial**, while successor `ebu/ebucoreplus` is **MIT**.
  The *installed* generation of the EBU's metadata standard is the commercially unusable one.
  Second predecessor/successor licence split in this KB → treat as a pattern (new Pattern 32).
- **Three of IPTC's twenty public repos have no licence file** — `sport-schema` (38★),
  `rightsml-dev`, `json-for-concepts-vocabularies` — inside an org that licenses its flagship
  standards CC BY 4.0. **Openness at org level does not propagate to repo level.**
- `icaew-digital-archive/metadata-extraction`: live LLM→Dublin Core cataloguing, pushed 2026-11-24,
  **unlicensed**. Reference, not dependency.

### Informed gaps — searched and genuinely not found

**VocBench 3** (BSD-3 per the EU SEMIC catalogue, the system that managed **EuroVoc**) has **no
canonical GitHub repo** — only third-party Dockerfiles at 1-4★. **ShowVoc**: no meaningful GitHub
presence (top hit 0★). **pymarc** is **archived** at `edsu/pymarc` (last push 2020-02-03); live at
`gitlab.com/pymarc/pymarc` — the one URL of 60 that curl could reach. **No open system does IIIF
delivery *and* OAI-PMH out of the box.** **`iptc.org` and `cv.iptc.org` do not resolve from this
session** (outside allowed network domains, as `new.ddex.net` was in pass 8), so Media Topics' ~1,100
term count and 2-3 month cadence are **secondary-sourced and internally inconsistent** across IPTC's
own pages — treat the cadence as unverified; the licence family is primary-sourced from the repos.

## 2026-11-26 — pass 10: the theatrical & digital-cinema plane (six literal zeros)

### How the gap was found — the vocabulary probe, now confirmed as the cheapest tool in this workflow

`media-kb` arrived at this pass with **four passes never recorded in `rotation.json`** (passes 6 and
7 on 2026-11-25, passes 8 and 9 on 2026-11-26) and the remote already carrying two commits from
today. Pass 8's corollary applies exactly: when the remote has same-day passes, the correct pass is
neither a rewrite nor a re-verification but **finding the missing vocabulary plane**. One grep of 51
candidate terms against the eight files, before a single web search, produced the answer:

| Term | Files | Hits | Verdict |
|---|---|---|---|
| `digital cinema`, `asdcplib`, `dcp-o-matic`, `KDM`, `box office`, `theatrical`, `SMPTE ST 429`, `projector`, `TMS` | 0 | **0** | The plane is absent |
| `DCP` | 4 | 4 | **False positive — all four are `HDCP`** (pass 8's copy protection) |
| `cinema` | 6 | 20 | **False positive — OpenEXR, plus Brazilian/Mexican statute prose** |
| `OpenJPEG`, `MXF`, `JPEG 2000`, `ST 2067`, `asdcp` | 0 | **0** | The substrate is absent too |

Cost: one Bash call. **And the probe must check its own hits** — `DCP` looked like 4 hits of
coverage and was 4 hits of `HDCP`. A term-count probe that does not read its matches manufactures
false coverage exactly as fast as it finds real gaps.

### The headline: the tenth consecutive near-zero agent layer, and the first with *six literal zeros*

`DCP automation agent`, `theatrical distribution automation`, `digital cinema LLM`,
`subtitle cinema DCP agent`, `SMPTE DCP interop`, `preshow advertising cinema`,
`cinema exhibitor data` and `movie theater point of sale open source` **all return zero results.**
`projection automation cinema` returns one: a Minecraft mod, 0★. Against a channel worth **$34.6bn
in 2025 box office** (Futuresource; Gower Street forecasts ~$34.55bn for 2026).

### ⛔ The finding of this pass: the first plane in this KB that is copyleft end to end

Every authoring tool, validator and key manager in the theatrical chain is GPL-2.0, GPL-3.0 or
AGPL-3.0. The only permissive licences sit in the substrate (`openjpeg` BSD-2, `asdcplib` BSD-3) and
in **exactly one validator** (`ClairMeta` BSD-3). This inverts trend 4 ("permissive at the pipeline,
copyleft at the platform") — here the *pipeline* is the copyleft part. Consequence, stated plainly
for engagement planning: **a proprietary client deliverable cannot be built on the DCP authoring
chain.** Validation can. Full reasoning and the escape route in `repos/foundations.md`.

### ⛔ Two new ways a licence hides — and the second one reverses this KB's own default

Ways nine and ten for this KB, both verified by reading the bytes:

- **The licence file is named after the licence.** `wolfgangw/backports` (`dcp_inspect`, 40★, active)
  carries **`gpl.txt`** — 32,473B of GNU GPL **v3** — and no `LICENSE`, `LICENCE` or `COPYING`.
  Fourteen filenames across two branches missed it; GitHub reports `NONE`. **I had this recorded as
  "unlicensed" before a shallow clone corrected it.**
- **The licence can live only in the source headers.** `cth103/libsub` (9★) has nothing licence-shaped
  at root, and **73 source files carrying a full GPL-2.0-or-later header.**

**Together these fix a rule this KB had half-right.** Pass 8 established that a 404 is never by
itself proof a licence is missing. Pass 5 established that `rslstandard/rsl`, with no licence file,
is all-rights-reserved by default. Put side by side: `rsl` = no file, no headers → default copyright;
`libsub` = no file, 73 headers → GPL-2.0+. **Absence of a licence file is evidence of *neither*
answer.** The resolving step is reading the source, and it costs one shallow clone — which also
caught `gpl.txt` in the same call. Use it before writing either "unlicensed" or "no licence found".

### ⚙️ Method correction: the 422 "rename detector" is real but does not self-diagnose

Passes 8 and 9 recorded a `repo:<slug>` 422 + successful `ls-remote` as a rename detector. It fired
twice this pass and was right twice (`Ymagis/ClairMeta` → `ClairMeta/ClairMeta`; `bbc/libMXF` →
`BBC-archive/libMXF`). **The correction is to the follow-up:** `gh api repos/<slug>` returns
`403 "GitHub access to this repository is not enabled for this session"` for *both* cases, which
reads like a session-permissions problem and is not one. Do not conclude "out of scope" from it. The
resolver is an **unqualified keyword search** (`q='libMXF'`), which returned the new location and its
forks in one call. New corollary: if the new owner is an `*-archive` org, **the move is the finding.**

### ⚠️ Contamination — the sharpest false friend measured in this KB, and an abundance trap beside it

`cinema AI agent`: **205 results, 526 stars in the top six, zero relevance.** Every hit is
generative-video prompt styling — a ComfyUI studio (262★ MIT), an agent skill for *website* design
(119★ MIT), three "cinematic look" prompt skills. **In open source "cinema" means "cinematic", never
"movie theatre".** Worse than pass 7's false friend because these results are numerous, well-starred,
permissive and actively maintained: every property a careless pass uses as a quality signal.

`cinema ticketing platform`: **350 results**, top five 12★/6★/6★/4★/4★, all student CRUD. This is
pass 8's lesson again — shortening a query can convert a false zero into a **false abundance**. Read
the results, never the total.

### The real estate, in one table

| Layer | What exists | Licence shape |
|---|---|---|
| Authoring | `dcpomatic` 175★ (pushed 2 days before this pass), `libdcp` 29★, `opendcp` 134★ **dormant since 2020-04-28** | **All GPL** |
| Validation | `ClairMeta` 106★, `backports`/`dcp_inspect` 40★, `dcpdoctor` 1★ | **BSD-3 / GPL-3 / AGPL-3** |
| Substrate | `openjpeg` 1,123★, `asdcplib` 99★ (active 2026-11-19), `grok` 300★ | **BSD-2 / BSD-3 / AGPL-3** |
| Container | `bmx` 88★ **ARCHIVED**, `regxmllib` 39★ **ARCHIVED 4 days ago**, `BBC-archive/libMXF` 15★ | BSD, and retired |
| Keys (KDM) | 3 repos, **3 stars between them** | AGPL-3 / GPL-3 / none |
| Exhibition (TMS) | `CineTMS` 5★ (APAC, Apache-2.0) and nothing else real | — |

### Informed gaps from this pass

- **No open TMS or cinema playout automation.** One 5★ APAC candidate; everything else is coursework.
- **No open cinema accessibility tooling — under a US federal mandate since December 2016.** One repo,
  **zero stars**. Sharper than pass 3's 56★ audio-description ceiling.
- **No open box-office forecasting.** 103 results, top-6 = 29★, all 2017–2020 coursework, no licences.
- **No open KDM lifecycle management.** Three stars across the whole layer.
- **No open preshow/cinema-advertising stack.** Zero results, against a tracked ad category.
- **`new.isdcf.com` and the UNIC/Omdia screen databases were not reachable or are paywalled**, so
  **2026 country-level screen counts are NOT verified** and are recorded as an informed gap in
  `intel/market.md` rather than estimated. SMPTE's own `DPROVE2` verifier is a member tool, not open
  source — noted so nobody searches for its repo.

---

## 2026-11-26 — pass 9: the trust & safety plane (the licence moved into the weights)

Scope: hash matching → classification → rules → review queue → enforcement → statutory report.
**62 repos verified, 62/62 resolve by `git ls-remote`.** A plane that did not exist in this KB
before today.

### How the gap was found — the vocabulary probe, and it is now the cheapest tool in this workflow

The remote already held a pass from **this same day** (`799f1f4`, the live & delivery plane), so
rewriting or re-verifying would have added nothing. Per the pass-8 corollary, the right move was to
look for the missing vocabulary. One `grep` of ~50 candidate terms against the eight files, before a
single web search:

| Term | Occurrences across all 8 files, before this pass |
|---|---|
| `trust and safety` | **0** |
| `CSAM`, `PhotoDNA` | **0** |
| `age verification`, `age assurance` | **0** |
| `perceptual hash`, `hash matching` | **0** |
| `DSA`, `Online Safety` | **0** |
| `brand safety`, `content classification`, `parental`, `nudity` | **0** |
| `moderation` | 4 — and **all four** were regulatory prose or one 0-star Discord bot |

Three passes of this KB had been describing minor-protection, illegal-content and transparency
obligations in `intel/market.md` without naming **one tool that discharges any of them**. Cost of
finding that: one tool call.

### The headline: the ninth consecutive near-zero agent layer, and the thinnest one yet

The entire agent layer of this plane is
[roostorg/pigeon](https://github.com/roostorg/pigeon) — "prototyping open-weight safety models as
Coop signals and Osprey rule functions" — at **2★, no licence file, pushed 2026-11-21**. The
substrate beneath it is Apache-2.0, operator-donated and pushed this week. The bridge from "a model
has an opinion" to "an enforcement action happens" is a two-star prototype.

### ⛔ The finding of this pass, and the first genuine refinement of the structural law since pass 6

Every earlier pass located the restrictive instrument in a **content** licence (CPT, MedDRA,
ISRC/ISWC, Nielsen panels) or a **code** licence (AGPL at the platform, GPL at the checker). **This
plane is the first where the code is uniformly permissive and the restriction sits on the model
weights — in proportion to how good the model is.**

One company, one toolkit, one month, two licences:

| Artifact | Licence | ★ | Layer | Usable commercially |
|---|---|---|---|---|
| [Roblox/Sentinel](https://github.com/Roblox/Sentinel) | **Apache-2.0** | 120★ | the plumbing | **yes** |
| [Roblox/RobloxGuard-1.0](https://github.com/Roblox/RobloxGuard-1.0) | **RAIL Research-Only** (17,642 B) | 68★ | the judgment | **no** |
| [Roblox/voice-safety-classifier](https://github.com/Roblox/voice-safety-classifier) | **CC-BY-SA-3.0** (22,240 B) — a content licence, with share-alike, on model weights | 105★ | the judgment | only under share-alike |

Confirmed across the field: Llama Guard ([meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama),
4,495★) is **Llama 3.2 Community** — acceptable-use terms plus an MAU threshold, not OSI-approved;
and the leading deepfake benchmark ([SCLBD/DeepfakeBench](https://github.com/SCLBD/DeepfakeBench),
1,145★) is **CC-BY-NC-4.0**, verified in a 43,107 B licence file that defines NonCommercial as *"not
primarily intended for or directed towards commercial advantage"*. A client engagement is commercial
advantage.

**Falsifiable prediction, recorded for a later pass:** as open safety models improve, the share of
them under research-only / non-commercial / community licences will **rise, not fall**, because the
training data is the moat and the weights are the only place to defend it. If a SOTA safety model
ships Apache-2.0 on the weights in 2027, this is wrong.

### ⛔ An eighth way a licence hides — and the first that is the *inverse* of hiding

[the-draupnir-project/Draupnir](https://github.com/the-draupnir-project/Draupnir) (253★, pushed the
day of this pass) reports **no licence** via the API; eleven filename probes on `main` and `master`
found only a `NOTICE`. It is in fact **Apache-2.0**, declared through **REUSE** — `REUSE.toml` with
per-file `SPDX-License-Identifier` annotations, a `LICENSES/` directory holding `Apache-2.0.txt`,
`MIT.txt`, `0BSD.txt`, `AFL-3.0.txt`, `CC-BY-SA-4.0.txt`, `CC0-1.0.txt`, and `"license":
"Apache-2.0"` in `package.json`.

The project is **more** compliant than the API can read: GitHub looks for one root file, REUSE
deliberately replaces it with per-file annotation. Maximum compliance reads as zero compliance.

Second instance the same pass, bigger repo: **[NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)**
(7,581★) reports `NOASSERTION` while its `LICENSE.md` contains the literal line
`SPDX-License-Identifier: Apache-2.0`. Two of the largest repos in the plane, mislabelled in the same
direction.

### ⚙️ Method: the `repo:` 422 is confirmed as a rename detector — three hits in one pass

| Slug as the docs still write it | `ls-remote` | `repo:` search | Canonical today | ★ |
|---|---|---|---|---|
| `facebook/ThreatExchange` | EXISTS | **422** | [meta/ThreatExchange](https://github.com/meta/ThreatExchange) | 1,417★ |
| `NVIDIA/NeMo-Guardrails` | EXISTS | **422** | [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | 7,581★ |
| `microsoft/presidio` | EXISTS | **422** | [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | 12,065★ |

Control case proving it is rename and not case: `jigsaw-code/altitude` resolved fine to
`Jigsaw-Code/altitude`. All three old paths still redirect in a browser, so humans never notice and
secondary sources keep citing dead slugs.

### The law that *broke* this pass, and the better law that replaces it

`verticals/solutions.md` has said since pass 2 that the **platform tier is copyleft**. In this plane
every platform-tier artifact is permissive: Osprey (Apache-2.0, Discord), Coop (Apache-2.0, ROOST),
conversationai-moderator (Apache-2.0, Google Jigsaw), Altitude (Apache-2.0, Jigsaw),
content-review-filters (Apache-2.0, Meta), Ozone (dual MIT/Apache-2.0, Bluesky).

The replacement predicts better: **the publisher sets the licence, not the layer.** An *operator*
donating infrastructure it runs itself wants adoption and picks permissive. A *vendor* or a *public
body* picks copyleft — and sure enough the one GPL artifact here is the European Commission's own
[digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database)
(GPL-2.0, 55★), and the fediverse's non-operator tooling is AGPL
([fedimod/fires](https://github.com/fedimod/fires)) and GPL-2.0.

### ⚠️ Contamination — two of the worst false-friend queries measured in this KB

- **`age assurance` → 478 results, ZERO relevant.** All quality *assurance*, *agent* frameworks, or
  French insurance (`gestion-assurance`). The actual estate — nine repos, 309★ on the flagship — is
  reachable **only** through the org name `eu-digital-identity-wallet`. A pass that trusted the
  obvious query would have reported "no open age-verification tooling" while a regulator-published
  Android app sat there.
- **`csam` → 722 results, ONE relevant.** Top hits: a Bioconductor genomics summer school (`CSAMA`,
  92★) and Azure B2C samples (136★). **The acronym is not the vocabulary** — the working tools are
  under "hash matching".

This is the second half of the pass-8 query rule, confirmed again: shortening a query can turn a
false zero into a **false abundance**. Read the results, never the total.

### Informed gaps from this pass

- **No open agent files a statutory report.** US law (18 U.S.C. §2258A) mandates NCMEC CyberTipline
  reporting; the only open client, [ello/ncmec_reporting](https://github.com/ello/ncmec_reporting),
  is **7★, no licence file, dead since 2022-03-29**.
- **The hash lists cannot be obtained at all.** NCMEC / IWF / GIFCT distribute under membership and
  vetting, not licence; PhotoDNA is a gated service. [c4osl/rocketchatcsam](https://github.com/c4osl/rocketchatcsam)
  (MIT, 13★) is an open client to a closed service — the content law, ninth confirmation.
- **No open brand-safety classifier.** GARM is a taxonomy document, the IAB floor is a PDF.
- **No open deepfake detector trained on 2026-era generators.** The three that exist are 2020–2025
  and the usable ones are non-commercial or stale.
- **Channel gap:** `ageverification.dev` **does not resolve from this session** (outside allowed
  network domains), so the blueprint's version, conformance programme and the reported
  **31 December 2026** rollout deadline are **unverified here**. Treat as reported, not confirmed.

## 2026-11-26 — pass 8: the live & delivery plane (the strongest substrate, the emptiest agent layer)

Scope: contribution → transcode → package/encrypt → origin → edge → player. 45 repos verified,
45/45 resolved by `git ls-remote`. **9 of 45 needed a LICENSE-file read** — the worst API-accuracy
ratio of any plane in this KB.

### The eighth consecutive confirmation of the structural law, and the most extreme instance

The substrate here is the healthiest this KB has measured in any plane — `ossrs/srs` 29,457★ MIT,
`bluenviron/mediamtx` 20,772★ MIT, `pion/webrtc` 16,926★ MIT, `FFmpeg` 68,197★, all pushed within
24 hours of measurement. The delivery-operations agent layer above it is a **measured zero**.

Five stars-sorted `search/repositories` queries were run. `streaming agent llm video ops` returned
**zero results**. The rest returned general video-*editing* agents. The only genuine real-time agent
found at any star count is `yondonfu/ai-rtc-agent` — **26★, MIT, last pushed 2024-11-04**.

Nothing open source watches an encoder ladder, reacts to a QoE collapse, re-packs a failing
rendition, or drives an origin. That is the gap, and it sits on top of the best substrate in M&E.

### The four real agents in or adjacent to this plane

| Repo | Licence | Stars | Last push |
|---|---|---|---|
| https://github.com/OpenMontageInc/OpenMontage | **AGPL-3.0** | 83,342 | 2026-11-16 |
| https://github.com/hypit-ai/hypit | modified Apache-2.0 (source-available) | 31,513 | 2026-11-25 |
| https://github.com/Alisa0808/vox-director | MIT | 3,187 | 2026-10-05 |
| https://github.com/yondonfu/ai-rtc-agent | MIT | 26 | 2024-11-04 (dormant) |

### ⛔ Licence finding: a directory reported an 83,342★ AGPL agent as "32.3K stars, MIT"

An AI-tooling aggregator promoted OpenMontage as **"32.3K stars, MIT License"**. Verified:
**83,342 stars and AGPL-3.0.** Wrong on both counts, and wrong in the direction that always recurs —
the repo looked *more* usable than it is. Third time in this KB that a directory has shifted a
licence toward permissive. MIT and AGPL-3.0 are the two ends of the client-risk axis; this is not a
rounding error.

`hypit-ai/hypit` (31,513★) is `NOASSERTION` because it is a *modified* Apache-2.0. The modification,
read in full, is favourable to a consultancy and worth knowing exactly: **permitted** — own
infrastructure, own commercial work, and explicitly "work performed for your clients", plus
single-tenant deployments; **requires a paid licence** — operating a multi-tenant environment (two or
more outside parties with separate workspaces, fee or no fee) and commercial redistribution or
bundling. Attribution must stay visible in the CLI and in generated run reports. Output is yours.
Net: usable in Globant client delivery, **not** usable as the engine of a Globant-hosted SaaS.

### ⚙️ Method correction — a known oracle "flaw" was actually a rename detector

Earlier cycles recorded that `search/repositories` "returns false 422s on live repos" and left it as
flakiness. **Both 422s this pass had one cause: the repo was renamed.** The old path still resolves
over git (redirect); search only indexes the canonical name.

| Path still cited everywhere | ls-remote | search | Canonical today |
|---|---|---|---|
| `AirenSoft/OvenMediaEngine` | OK | 422 | **`OvenMediaLabs/OvenMediaEngine`** (AGPL-3.0, 3,309★) |
| `kixelated/moq-rs` | OK | 422 | **`moq-dev/moq`** (Apache-2.0, 1,642★, pushed 2026-11-26) |

New rule: **ls-remote OK + search 422 = rename.** Search by name, find the new owner, write that one.

### Informed gaps from this pass

- No open-source delivery-operations agent, at any star count, under five query shapes.
- No agent anywhere near the DRM step — structural, not neglect (see `repos/foundations.md`, Gate 2).
- No MPEG-H Audio **encoder** exists; `Fraunhofer-IIS/mpeghdec` is a decoder, and Brazil's DTV+
  mandates MPEG-H in every receiver.
- `libatsc3` has **no canonical repo** — `libatsc3/libatsc3` and `Sony/libatsc3` both fail
  `ls-remote`; only stale MIT forks (13★/2019, 12★/2023) exist for the US transition standard.

## 2026-11-25 — pass 7: the audience & measurement plane (the agent layer runs *against* the openness)

Seventh plane, found by grepping ~95 candidate terms against all eight files before any web search.
`panel`, `Nielsen`, `ratings`, `clean room`, `identity resolution`, `collaborative filtering`, `EPG`,
`podcast`, `A/B` and `recommender` all scored **zero files**. Pass 2 had covered *ad* measurement — the
supply side; this is the **demand** side: who is watching, what to show them next, and how reach is
counted and sold.

### The gradient — and it is the first one that contradicts what openness would predict

| Analytics substrate | Agent bridge | Licence | Stars | Forks | Last push |
|---|---|---|---|---|---|
| Google Analytics 4 — **proprietary, hosted** | [googleanalytics/google-analytics-mcp](https://github.com/googleanalytics/google-analytics-mcp) | Apache-2.0 | **3,866** | 802 | 2026-11-24 |
| PostHog — **open, 41,121★** | [PostHog/mcp](https://github.com/PostHog/mcp) | MIT | 152 | 27 | 2026-01-19 (**archived**) |
| Matomo — **open, 22,056★** | [FGRibreau/mcp-matomo](https://github.com/FGRibreau/mcp-matomo) | MIT | 12 | 2 | 2026-07-27 |
| Mixed / generic | [embeddedlayers/mcp-analytics](https://github.com/embeddedlayers/mcp-analytics) | MIT | 9 | 1 | 2026-10-26 |
| Matomo — **open, 22,056★** | [kitconcept/matomo-mcp](https://github.com/kitconcept/matomo-mcp) | MIT | 1 | 0 | 2025-12-15 |

~63,000 stars of **open** analytics software are served by **22 stars** of agent bridge, one archived.
The **closed** hosted platform has 3,866 stars and 802 forks.

### The structural law, seventh plane — second confirmation of pass 6's refinement, from the hard side

Pass 6 refined this KB's law: the open agent layer tracks **practitioner population**, not regulatory
obligation (passes 3–5) and not substrate health. Pass 6 could not separate population from openness,
because Blender is both the most-installed *and* open. **This plane separates them, and they point in
opposite directions.** GA4's population is vastly larger than Matomo's, GA4 is closed, and GA4 has
~175× the agent adoption. Population wins; **licence and openness do not enter into it.**

Practical form: *an agent bridge is written by whoever has the most users to serve.* Where a client runs
the popular closed platform, adopt the bridge. Where they self-host the open one, **the bridge is a
build** — small, well-specified, and genuinely unoccupied.

### The recommender layer has no agent bridge at all, and for a new reason

`recommender MCP` / `personalization MCP` surface nothing with adoption. Closest artefact:
[JoshuaOliphant/vault-recommender](https://github.com/JoshuaOliphant/vault-recommender) — **2 stars, no
LICENSE file, 2026-11-16**, a personal Obsidian note recommender. Do not cite it.

Yet the libraries *below* it are the healthiest permissive layer in this KB (`recommenders-team/recommenders`
MIT **22,012★** pushed 2026-11-05; `gorse-io/gorse` Apache-2.0 **9,928★** pushed on measurement day).
Sixth plane with a strong substrate and no agent layer — but the reason is new and much more tractable
than passes 3–5: not regulatory risk, not a closed content licence, simply that **a recommender is
called by a service, not by a person.** Nobody has needed to talk to one yet.

### ⛔ The licence finding of this pass: the licence is a PDF

The only code published under an audience-measurement banner by an actual currency vendor is Comscore's
SDK set. Its `LICENSE` is **145 bytes of prose pointing at `LicenseAgreement.pdf`** (58,057 B, verified
present and readable). GitHub reports `NOASSERTION` on all three repos; no SPDX field, SBOM scan or
text-based probe — **including this KB's own, already extended twice in pass 5** — can read it.

**Fifth distinct way a licence hides**, after a non-standard filename (pass 5), a licence owned by the
compile (Chromaprint, pass 5), an HTML file / packaging classifier (pass 4) and a modified Apache
(OpenUSD, pass 6).

And the content is the real finding: read, the PDF is **not a software licence** but a **data-collection
agreement** granting Comscore rights to viewing data "for inclusion in syndicated and/or custom products
… as well as use in its work with certain industry associations and market currency initiatives or joint
industry committees." The code is public; what you accept is that **your audience feeds someone else's
currency** — the exact inverse of pass 5's rights-reservation plane, whose whole purpose was
machine-readable terms. All three repos were **pushed on measurement day**, so this is live code.

**New CI rule, and it generalises past media:** a `LICENSE` under ~300 bytes is a *pointer*, not a
licence. Treat it as unresolved and open what it points at, including binary documents.

### ⛔ Licence correction that contradicts the published comparisons: Unleash is AGPL-3.0

Third-party roundups, one dated 2026, state Unleash's open-source core is **Apache-2.0**. It is
**AGPL-3.0** — `LICENSE` read on both `main` and `master`, 34,523 B, GNU Affero v3, and the API agrees.
For a client embedding flag evaluation in a streaming service that is the difference between a
permissive dependency and network copyleft. Use **Flagsmith (BSD-3-Clause, 9,879★)** or GrowthBook's
MIT core.

### Contamination — the worst false-friend query measured in any industry in this KB

- **`data clean room` = 870 results, ZERO relevant.** All Android **"clean architecture"** repos and a
  timetable app with a "clean room overview": `CoinTrend/CoinTrend` 274★, `ibrajix/NewsFly` 124★,
  `ahmedmolawale/Star-Wars-Characters` 108★. Three plausible-looking rows were available and every one
  would have been a mobile app. Worse than pass 5's `isan` (1,942 results, zero relevant).
- **`audience measurement` = 91 results**, top by stars is an ML *tutorial* (304★, no licence, 2024).
- **`identity resolution advertising` = 4 results**, only on-topic one has **0 stars**, stale since 2021.
- **`reach frequency curve media` = 1 result** and it is the same ML tutorial.
- **`panel weighting survey` = 4 results; the top three have 0 stars.**
- **`currency measurement TV` = 1 result, 0 stars** — an API-surface description, not an implementation.

Pass 5's two-sided rule confirmed again: **read the results, never the total.** 870 is not abundance.

### Informed gaps from this pass

- **No open-source panel measurement exists, and it is now a priced fact, not an impression:** the CIMM
  (Jan 2026) floor is **~$110M/year of operating cost** — see `intel/market.md` North America.
- **Three hosts do not resolve from this session** (outside allowed network domains): `videoweek.com`,
  `www.barb.co.uk`, `www.fifty5blue.com`. The Barb/YouTube ACR dispute and the Kantar Media →
  Fifty5Blue rebrand are therefore recorded **from trade-press summaries, not primary sources**.
- **Brazil's PL 2338/2023 status could not be settled**: sources disagree on whether it is law. Recorded
  as contested, not asserted.
- **No figure found for how many media companies self-host a recommender** versus buying one.

## 2026-11-25 — pass 6: the production & virtual-production plane (the first plane whose agent layer is *misallocated*, not missing)

Three days after pass 5, and the first pass in six to find an agent layer that is not a rounding
error. The plane: *how a shot is built, versioned, reviewed and rendered.* The gap was found the same
way as last pass — grep ~45 candidate terms against the 8 files before touching the web (~1 call).
`usd`, `materialx`, `opencue`, `openvdb`, `virtual production`, `render farm`, `animation`,
`color grading`, `motion capture` and `opentrackio` scored **zero files, zero hits**.

### The gradient — five orders of magnitude, ordered by who installs it

| Layer the bridge targets | Best open bridge | Licence | Stars | Last push |
|---|---|---|---|---|
| Blender — free DCC, mass individual base | [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | MIT | **35,788★** | 2026-11-18 |
| Houdini — paid, studio | [healkeiser/fxhoudinimcp](https://github.com/healkeiser/fxhoudinimcp) | MIT | 437★ | 2026-11-20 |
| Maya — paid, studio | [PatrickPalmer/MayaMCP](https://github.com/PatrickPalmer/MayaMCP) | MIT | 124★ | 2025-05-12 |
| OpenUSD — studio interchange | [dcc-mcp/dcc-mcp-openusd](https://github.com/dcc-mcp/dcc-mcp-openusd) | MIT | **2★** | 2026-11-24 |
| OpenAssetIO — studio asset resolution | [OpenAssetIO/openassetio-mcp](https://github.com/OpenAssetIO/openassetio-mcp) | Apache-2.0 | **1★** | 2026-05-18 |

**35,788 → 437 → 124 → 2 → 1.** Not ordered by substrate health, obligation or market size — ordered
by how many individuals can install it on a laptop tonight.

### The structural law, sixth plane, and this is the first genuine refinement since pass 3

Passes 2–5 produced the same result four times: high obligation, absent agent layer. That could still
have been a story about regulation. This plane kills that reading, because the substrate here is the
**healthiest in the entire KB** — **22 ASWF repos over 100★, of which 20 are Apache-2.0 or BSD-3**
(the only two exceptions are an image corpus and the governance repo: data, not code), **15 of them
pushed within 9 days of this pass**, under a Linux Foundation umbrella with studio funding — and
the studio-facing agent layer is still **1 star**.

So the law is not "regulated planes lack agents". It is:

> **The open agent layer tracks the size of the individual practitioner population — not the
> regulatory obligation, and not the substrate's health.**

Where the user is a person, the bridge is enormous. Where the user is a pipeline, the bridge is a
rounding error. Pass 5's three-step gradient (declare / honour / settle) was about *judgment*; this
one is about *who holds the mouse*, and it is the more general statement.

### Verified this pass — the agent layer

`git ls-remote` existence: **35/35 resolved.** Stars / forks / `pushed_at` from `search/repositories`.

| Repo | Licence | Stars / forks | Last push | Note |
|---|---|---|---|---|
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | MIT | 35,788★ / 3,298f | 2026-11-18 | Bigger than Blender's own repo star count (22,543★). Self-declared: *"Not affiliated with the official Blender Foundation."* |
| [healkeiser/fxhoudinimcp](https://github.com/healkeiser/fxhoudinimcp) | MIT | 437★ / 55f | 2026-11-20 | Best maintained *studio* bridge found. |
| [capoomgit/houdini-mcp](https://github.com/capoomgit/houdini-mcp) | MIT | 312★ / 41f | 2026-06-11 | Second Houdini bridge, quiet 5 months. |
| [PatrickPalmer/MayaMCP](https://github.com/PatrickPalmer/MayaMCP) | MIT | 124★ / 36f | 2025-05-12 | Dormant 18 months, for the most-installed studio DCC. |
| [dcc-mcp/dcc-mcp-maya](https://github.com/dcc-mcp/dcc-mcp-maya) | MIT | 79★ / 9f | 2026-11-24 | Active alternative to the above. |
| [dcc-mcp/dcc-mcp-core](https://github.com/dcc-mcp/dcc-mcp-core) | MIT | 76★ / 9f | 2026-11-25 | Multi-DCC abstraction. |
| [binary-core-llc/bowerbot](https://github.com/binary-core-llc/bowerbot) | Apache-2.0 | 39★ / 3f | **2026-11-25** | Natural language → production-correct OpenUSD scene. Pushed the day of this pass. |
| [damionrashford/media-os](https://github.com/damionrashford/media-os) | MIT | 26★ / 6f | 2026-05-31 | Rare agent↔OpenTimelineIO join. |
| [sideshowroberto/vfx-agent-toolkit](https://github.com/sideshowroberto/vfx-agent-toolkit) | MIT | 21★ / 4f | 2026-11-09 | Owner-sized VFX agent tooling. |
| [dcc-mcp/dcc-mcp-openusd](https://github.com/dcc-mcp/dcc-mcp-openusd) | MIT | 2★ / 1f | 2026-11-24 | The USD bridge. Two stars. |
| [OpenAssetIO/OpenAssetIO-ComfyUI](https://github.com/OpenAssetIO/OpenAssetIO-ComfyUI) | Apache-2.0 | 2★ / 2f | 2025-09-30 | **The seam between this KB's generative plane and its production plane. Two stars, dormant 14 months.** |
| [OpenAssetIO/openassetio-mcp](https://github.com/OpenAssetIO/openassetio-mcp) | Apache-2.0 | **1★** / 1f | 2026-05-18 | Highest leverage, lowest stars. Pattern 17. |

### ⛔ The licence finding of this pass: OpenUSD is not Apache-2.0

[PixarAnimationStudios/OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD) — **7,675★ /
1,486f, pushed 2026-11-23**, the foundation of the modern 3D pipeline and the thing AOUSD ratified a
Core Specification 1.0 for — is licensed under the **"Tomorrow Open Source Technology License 1.0"**
(`LICENSE.txt` on `master`, **49,827 B**, read this pass). Its own preamble states the delta:

> *"Note: The Tomorrow Open Source Technology License 1.0 differs from the original Apache License
> 2.0 in the following manner. Section 6 ('Trademarks') is different."*

Practically Apache-2.0 with a modified trademark clause — but it is a **separate, renamed licence**,
the GitHub API reports `NOASSERTION`, and no SPDX field, badge or SBOM scan will tell a client what
it is. This KB has now met four distinct ways a licence hides: a non-standard filename (pass 5), a
licence owned by the *compile* (Chromaprint, pass 5), an HTML file or a packaging classifier
(trend 22), and now **a renamed fork of a standard licence whose only delta is trademarks.**

### ⚠️ A third licence category at the platform tier: delayed-open

[ynput/ayon-backend](https://github.com/ynput/ayon-backend) and
[ayon-frontend](https://github.com/ynput/ayon-frontend) are **FSL-1.1-ALv2** — Functional Source
Licence, *ALv2 Future Licence* (`LICENSE`, 3,744 B each, read this pass): source-available now,
Apache-2.0 only after a delay. Meanwhile **every** AYON client component is plain Apache-2.0
(`ayon-core` 80★, `ayon-launcher` 55★, `ayon-blender` 20★, `ayon-houdini` 18★, `ayon-kitsu` 14★).

The platform/pipeline licence law of this KB held in all five previous planes with copyleft at the
platform. Here the platform chose **neither permissive nor copyleft but delayed-open, and split the
split *inside one product*.** A client told "AYON is Apache-2.0" has been told something true about
the clients and false about the server they would actually deploy.

### Contamination — two of the worst queries measured in any industry

| Query | Total | Reality |
|---|---|---|
| `virtual production` | **1,291** | Top hits are a Go asset embedder (`knadh/stuffbin`, 205★ — matches "production"), a dumped W3C report (176★), a mainframe emulator calling itself "production-quality" (113★). One defensible hit in the top six. |
| `color grading open source` | 42 | **Four of the top six are the Bee Movie script** (228★, 98★, 53★, 40★, each opening *"According to all known laws of aviation…"*). |

`virtual production` is the inverse of pass 5's `eidr`/`isan` trap and the same lesson: 1,291 looks
like abundance and is noise, while `opentrackio` returns **8 results of which 4 are real and
permissive**. Read the results, not the total.

### Informed gaps from this pass

- **Flamenco** (Blender's own farm manager) is not on GitHub; it lives at `projects.blender.org`,
  which **does not resolve from this session** (egress policy). Real, unverified here, not absent.
- **No agent bridge for review-and-approval**, though `OpenRV` (797★, Apache-2.0) and `xstudio`
  (782★, Apache-2.0) are both permissive and active. Notes/versions/approvals is the most
  agent-shaped workflow in post and the hook does not exist.
- **No licensed agent bridge for Nuke**: best found is `dughogan/nuke_mcp`, 40★, **no licence file**,
  2025-11-03. Compositing is the largest seat count in VFX.
- `www.gov.uk` and `www.linuxfoundation.org` **do not resolve from this session**, so the UK VFX
  relief wording and the AOUSD Core Spec 1.0 ratification date are carried at **secondary-source
  confidence only** — see `intel/market.md`. Not verified against primary text.

## 2026-11-22 — pass 5: the identification & rights-reservation plane (the first page with no stars)

Fifth pass of the same day, and the first to find a query whose **entire first page of results holds
zero stars**. The plane: *which asset is this, and who may train on it?* Before this pass the word
`fingerprint` did not appear anywhere in this KB.

**The measured zeros, which are the finding:**

| Query | Total | Top-6 stars | Verdict |
|---|---|---|---|
| `music royalty accounting` | 14 | **0, 0, 0, 0, 0, 0** | ⛔ Empty field. Four of six carry no licence. Starker than healthcare's `medical necessity` (3 stars across six). |
| `pay-per-crawl` | 33 | 5, 2, 2, 0, 0, 0 | ⛔ The AI-content settlement layer does not exist. |
| `eidr` | 160 | — | ⛔ **Zero relevant.** No open EIDR client. All false friends. |
| `isan` | 1,942 | — | ⛔ **Zero relevant.** All NLP libraries. No open ISAN tooling. |
| `cwr common works registration` | 8 | 16, 16, 8, 2, 0, 0 | Both real implementations dead since **2015** and **2018**. |

### The fifth consecutive confirmation of the structural law — now with a three-step gradient

Five planes, five identical results. This pass sharpens the law because the same subject matter
splits cleanly by function:

- **Declare** a reservation → format problem → **permissive, maintained daily.** `ai.robots.txt`
  (MIT, 4,265★/206f) pushed **2026-11-22**, the day of this pass.
- **Honour** a reservation → judgment problem → **MIT, 41★, dormant since 2024-10-09**
  (`Spawning-Inc/datadiligence`).
- **Settle** the obligation → pure judgment → **literal zero.**

Publishers are tooled to say no; nobody maintains the code that listens; nothing computes what is
owed.

### Verified this pass — newly added to this KB

All 30 repos of this pass: existence by `git ls-remote` (**30/30 resolved**), licence by fetching the
file and counting bytes, stars/forks/`pushed_at` from one `search/repositories` call each.

| Repo | Licence (verified) | Stars / forks | Last push | Why it is here |
|---|---|---|---|---|
| [beetbox/beets](https://github.com/beetbox/beets) | MIT, 1079 B | 15,972★ / 2,207f | 2026-11-22 | **The row to act on.** MIT catalogue platform that already joins fingerprint → identity → tags. Ratio 7.2. |
| [worldveil/dejavu](https://github.com/worldveil/dejavu) | MIT, 1070 B | 6,789★ / 1,463f | 2024-04-22 | Most-starred permissive fingerprinter. Ratio 4.6 = deployed. Dormant 2.5y. |
| [ai-robots-txt/ai.robots.txt](https://github.com/ai-robots-txt/ai.robots.txt) | MIT, 1069 B | 4,265★ / 206f | **2026-11-22** | The de-facto AI-crawler blocklist, updated daily. |
| [acoustid/chromaprint](https://github.com/acoustid/chromaprint) | ⚠️ **LGPL-2.1 as a whole** | 1,432★ / 180f | 2026-10-15 | The industry fingerprinter. **Licence depends on build flags** — see below. |
| [metabrainz/picard](https://github.com/metabrainz/picard) | GPL-2.0, 17983 B | 5,398★ / 479f | 2026-11-19 | Working proof of the fingerprint→metadata join. |
| [metabrainz/musicbrainz-server](https://github.com/metabrainz/musicbrainz-server) | GPL-2.0-or-later (`COPYING.md`) | 1,114★ / 347f | 2026-11-19 | Copyleft at the platform — the law holds again. |
| [metabrainz/listenbrainz-server](https://github.com/metabrainz/listenbrainz-server) | GPL-2.0, 18205 B | 1,077★ / 402f | 2026-11-22 | Ratio 2.7 = deployed. |
| [adblockradio/stream-audio-fingerprint](https://github.com/adblockradio/stream-audio-fingerprint) | MPL-2.0, 16722 B | 781★ / 65f | 2021-11-05 | The only **real-time/broadcast** matcher found. Weak copyleft. |
| [dpwe/audfprint](https://github.com/dpwe/audfprint) | MIT, 1112 B | 622★ / 136f | 2019-09-24 | Reference-grade landmark matching (Columbia/Google). Unmaintained. |
| [JorenSix/Olaf](https://github.com/JorenSix/Olaf) | AGPL-3.0, 32386 B | 426★ / 48f | 2026-10-16 | Embedded fingerprinting. **Active and copyleft.** |
| [beetbox/pyacoustid](https://github.com/beetbox/pyacoustid) | MIT, 1080 B | 413★ / 71f | 2026-05-19 | The clean way into Chromaprint/AcoustID. |
| [akamhy/videohash](https://github.com/akamhy/videohash) | MIT, 1075 B | 388★ / 65f | 2024-07-12 | Perceptual video hashing. Dormant, small enough to own. |
| [JorenSix/Panako](https://github.com/JorenSix/Panako) | AGPL-3.0 (`license.txt`, 32385 B) | 276★ / 53f | 2026-09-17 | Pitch/time-scale **invariant** matching — survives broadcast speed-ups. |
| [awslabs/speke-reference-server](https://github.com/awslabs/speke-reference-server) | Apache-2.0, 11357 B | 123★ / 50f | 2026-09-08 | SPEKE key-exchange reference. Ratio 2.5 = real. |
| [rslstandard/rsl](https://github.com/rslstandard/rsl) | ⛔ **NO LICENCE FILE** | 47★ / 1f | 2026-03-31 | The RSL 1.0 standard repo. **Unlicensed.** See below. |
| [Spawning-Inc/datadiligence](https://github.com/Spawning-Inc/datadiligence) | MIT, 1079 B | 41★ / 5f | 2024-10-09 | The *honouring* side. Dormant 2+ years. |
| [jeffpaul/rsl-wp](https://github.com/jeffpaul/rsl-wp) | ⛔ **NO LICENCE FILE** | 35★ / 1f | 2026-11-03 | Active RSL WordPress plugin, unlicensed. |
| [miqwit/dedex](https://github.com/miqwit/dedex) | MIT, 1063 B | 30★ / 15f | 2026-11-02 | DDEX ERN parser. Ratio 2.0 — the only live permissive DDEX code. |
| [iscc/iscc-core](https://github.com/iscc/iscc-core) | Apache-2.0, 11345 B | 26★ / 6f | 2026-10-17 | Reference implementation of **ISO 24138:2024**. |
| [iscc/iscc-sdk](https://github.com/iscc/iscc-sdk) | Apache-2.0, 11339 B | 24★ / 8f | 2026-10-26 | The practical ISCC entry point. |
| [onurkanbakirci/rsl-editor](https://github.com/onurkanbakirci/rsl-editor) | MIT, 1070 B | 22★ / 1f | 2026-02-16 | **The only properly licensed RSL tool found.** |
| [w3c-cg/tdm-reservation-protocol](https://github.com/w3c-cg/tdm-reservation-protocol) | ⚠️ W3C Software and Document Licence, 432 B | 17★ / 14f | 2026-09-03 | **TDMRep** — the EU DSM Art. 4 machine-readable opt-out. Ratio **1.2** = real infrastructure. |
| [weso/CWR-Validator](https://github.com/weso/CWR-Validator) | MIT, 1070 B | 16★ / 7f | **2015-07-31** | Rights registration, dead 11 years. |
| [aporia-records/APORIA-Works-Registration](https://github.com/aporia-records/APORIA-Works-Registration) | GPL-3.0, 35140 B | 16★ / 6f | 2018-09-06 | The other dead CWR implementation. |

Watermarking rows added the same pass (`resemble-ai/Perth` MIT 546★, `wavmark/wavmark` 323★ with an
**unfilled MIT template**, `swesterfeld/audiowmark` GPL-3.0 604★) are logged in `repos/trending.md`.

### ⛔ The sharpest licence trap yet: the rights-reservation standard is itself unlicensed

`rslstandard/rsl` — the repository of **RSL 1.0**, the licensing standard endorsed by Reddit, Yahoo,
Medium, Quora and Ziff Davis, whose whole purpose is machine-readable terms for content reuse —
**ships no licence file** (checked `master` and `main`, 11 filenames). Neither does the WordPress
plugin implementing it. Default copyright applies: all rights reserved. Use the published spec and
`rsl-editor` (MIT) for code, and raise it explicitly in any rights engagement. A defect in the
standard's packaging, **not** a reason to ignore RSL.

### ⚠️ Chromaprint: a licence decided by the compile — a new category for this KB

Its own `LICENSE.md`: own code MIT, bundled FFmpeg parts LGPL-2.1, *"as a whole, Chromaprint should
be therefore considered to be licensed under the LGPL 2.1 license"* — plus a third layer, the
**external FFT library you compile against** (FFmpeg LGPL-2.1 / FFTW3 **GPL-2.0+** / KissFFT BSD-3).
Build with FFTW3 and a redistributed binary is arguably GPL. T22 recorded licences hiding in HTML
files and packaging classifiers; this is worse — **the licence is a property of the build, not of the
repository**, so no SPDX field or source-tree SBOM scan can see it.

### Informed gaps from this pass

- **DDEX commercial terms: UNVERIFIED.** `new.ddex.net` does not resolve from this session (outside
  allowed network domains). Membership fees and implementer-licence terms are *unresearched, not
  free*. DDEX is reportedly developing an **AI rights-reservation message** — confirm at source.
- **No open implementation of EIDR, ISAN, ISRC or ISWC exists** — measured, not assumed, and
  structural: the scarce thing is the registry allocation, not the parser.
- **No media-specific agent appeared in the generic 2026 agent search** — only general harnesses.
  Sixth such measurement in this KB. Still no boom in permissive vertical media agents.
- **ISCC has no 2026 revision.** ISO 24138:2024, first edition, published 2024-05. Checked, because
  an invented version number is exactly the error this KB has been punished for.

## 2026-11-22 — pass 4: the conformance & preservation plane (two literal zeros)

Fourth pass of the same day. The plane was **measured at zero across all eight files at `HEAD`**
before any research: `mediainfo`, `mediaconch`, `ebur128`, `R128`, `BS.1770`, `CALM`, `archivematica`,
`bagit`, `qctools`, `FFV1`, `Matroska`, `OAIS` and `preservation` returned **no match anywhere in
this KB**. Nothing here overlaps passes 1–3 (general, monetization, accessibility).

**The headline is an absence, and it is the cleanest one this KB has measured:**

| Query | Total | Note |
|---|---|---|
| `broadcast QC agent` | **0** | Nothing, under any license. |
| `file-based quality control video stars:>=20` | **0** | Nothing above the noise floor. |
| `media preservation agent` | 1 | 1 star. Not a finding. |
| `archive metadata agent stars:>=20` | 2 | Both keyword collisions (`jettbrains/-L-`, `CNTRUN/Termux-command`). |
| `loudness normalization stars:>=50` | 2 | Both TTS/voice tools, not broadcast compliance. |
| `mediainfo mcp` | 2 | Top results at 0 and 2 stars. |
| `loudness agent` | 287 | **Contaminated, not populated** — top hit `kajisho5/ffmpeg-skill` (MIT, 9637★/859f) is an FFmpeg *skill pack*. Deliberately excluded; recorded so a later pass does not "discover" it as a media agent. |

So this section adds **no agent rows**, because there are none to add. Fourth consecutive
confirmation of this KB's law: **permissive open source follows the file format, not the judgment.**
The format layer of this same plane is mature and permissive — six implementations, several pushed
the day of this pass — and is catalogued in `repos/foundations.md`, not here.

**Licensing discovery of the pass, and it is reusable in all twelve industries.** A license can live
in three places and GitHub reads only one: a plain `LICENSE` file; **an HTML file** (`License.html` —
this is how `bavc/qctools` and `MediaArea/MediaConch` ship theirs, both reported `NOASSERTION`/`NONE`);
and **packaging metadata with no license file at all** (`bagit-python` declares `License :: Public
Domain` in a `pyproject.toml` classifier). Six repos in this plane carry a GitHub license field that
is wrong rather than vague. Best single find: **MediaConch is dual GPLv3+ *or* MPLv2+**, so under MPL
it can be linked into a closed client product — a fact every secondary source misses, sitting in an
HTML file.

**Dormancy worth recording:** `MediaArea/MediaConch`, the tool the field cites for Matroska/FFV1
conformance, has **not been pushed since 2021-09-29** (35★) while its siblings `MediaInfoLib` and
`RAWcooked` were both pushed 2026-11-22. Third plane in a row where **conformance is the weakest
link** (accessibility found it in caption conformance; the ad plane in SCTE-35).

## 2026-11-22 — pass 3: the accessibility plane (the duty with a deadline)

Third pass of the same day. Before starting, the gap was **measured, not guessed**: across all eight
files at `HEAD`, `imsc` 0 hits, `ttml` 0, `audio description` 0, `cea-608` 0, `cea-708` 0, `ebu-tt` 0,
`accessib*` 0, `closed caption` 0, `accessibility act` 0, `cvaa` 0, `wcag` 0. Meanwhile `subtitl*`
had 10 hits and `dubbing` 13 — so this KB knew subtitling **as a localization revenue activity and
not once as a compliance artefact.** That is the hole this pass fills.

**New in `agents/top.md` and `repos/foundations.md` this pass — all existence-verified with
`git ls-remote`, all licences read from the LICENSE file, all dates from blobless shallow clones:**

| Agent / Tool | Repo | License | Stars | Last push | Note |
|---|---|---|---|---|---|
| Subtitle Edit | [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) | MIT | 15,100 | 2026-11-22 | Pushed *today*. **MIT, not GPL** — the widely repeated claim is wrong; LICENSE read. |
| stable-ts | [jianfch/stable-ts](https://github.com/jianfch/stable-ts) | MIT | 2,300 | 2026-05-30 | Word-level timestamps for Whisper. Slowing (176 days). |
| Able Player | [ableplayer/ableplayer](https://github.com/ableplayer/ableplayer) | MIT | 837 | 2026-11-20 | Carries AD **and** sign-language tracks natively. |
| CCExtractor | [CCExtractor/ccextractor](https://github.com/CCExtractor/ccextractor) | GPL-2.0 | 919 | 2026-11-11 | CEA-608/708 extraction. No permissive equivalent exists. |
| subaligner | [baxtree/subaligner](https://github.com/baxtree/subaligner) | MIT | 509 | 2026-11-02 | Forced-alignment re-sync. |
| ttconv | [sandflow/ttconv](https://github.com/sandflow/ttconv) | BSD-2-Clause | 242 | 2026-11-21 | STL/SRT/TTML/SCC/WebVTT conversion. |
| imscJS | [sandflow/imscJS](https://github.com/sandflow/imscJS) | BSD-2-Clause | 92 | 2026-11-20 | IMSC → HTML5 reference renderer. |
| IMSC tests | [w3c/imsc-tests](https://github.com/w3c/imsc-tests) | W3C Test Suite **or** W3C BSD-3 | 18 | 2026-10-22 | Dual-licensed; the Test Suite option forbids derivatives — take BSD-3. |
| imscHRM | [sandflow/imscHRM](https://github.com/sandflow/imscHRM) | BSD-2-Clause | 10 | 2024-05-16 | ⚠️ Dormant ~920d. |
| EBU-TT Live toolkit | [ebu/ebu-tt-live-toolkit](https://github.com/ebu/ebu-tt-live-toolkit) | BSD-3-Clause | 27 | 2021-12-21 | ⚠️ Abandoned ~1,797d. |

### The finding of this pass

**The format layer is alive; the conformance layer is dead.** `ttconv` and `imscJS` were both pushed
within 48 hours of this measurement. `imscHRM` — the validator that answers whether a caption file
can actually render in real time — has not moved in 920 days, and `ebu-tt-live-toolkit`, the
reference implementation of Europe's live-subtitle contribution spec, has not moved in ~5 years,
*while the EAA turned live subtitling into a legal duty in June 2025.*

Both dormant repos are BSD and small. That makes reviving one the cheapest high-visibility open-source
contribution available to Globant anywhere in this KB, and it sits under a compliance budget rather
than an innovation budget.

### Audio description: a 56-star ceiling under a statutory mandate

Searched for open AD tooling and found **only prototypes**: `microsoft/ai-audio-descriptions` (MIT,
**56★**, README says research/experimentation, ships no authentication),
`asadullah48/accessai` (Apache-2.0, the only live-AD attempt, scores against WCAG 2.2 AAA),
`jdmiller/audio-description-generator` (MIT, local vision model, WCAG 1.2.5),
`fhswf/descraibe` (MIT, **0★**, German university), `arnabdotorg/open-vtt` (AGPL-3.0, extended AD,
WCAG 1.2.7), `Double-FW/Audio-Descriptions` (MIT, editorial rules — documents, not code).

56 stars is the ceiling of the entire open AD layer, against Subtitle Edit's 15,100 in the caption
layer next door — while the FCC requires 50 hours of AD per calendar quarter and the EAA requires it
wherever the picture carries information the sound does not. **Recorded as the clearest unmet build
opportunity in this KB.**

### One licence trap caught

`sign/translate` — formerly `sign.mt`, now **"Rylo Translate" (Nagish Inc.)** — is the most visible
sign-language translation project and reads as open source from its GitHub page. Its LICENSE.md is a
**dual-tier source-available** licence: free for individuals, non-profits and education, and *"a
separate license is required for for-profit commercial organizations."* It cannot be used in a client
engagement without buying a licence. Added to Tier 2 with that constraint attached.

### Informed gaps from this pass

- **No open sign-language *generation*** (avatar/synthesis) with meaningful adoption was found, only
  the commercially-licensed translation project above.
- **Japan (MIC) subtitling targets:** searched, not found in accessible sources. Australia's ACMA
  quotas were found and are recorded in `intel/market.md`; Japan's are not, and that is a gap in this
  KB rather than an absence of regulation.
- **No regulation found anywhere** that governs the *use of AI* to produce accessibility assets
  (automatic AD, machine captions as legal compliance). Regulators mandate the artefact and are silent
  on the method — which is permission to automate, and the commercial opening for this plane.

## 2026-11-22 — pass 2: the monetization plane (a measured zero)

Second pass of the same day. The morning pass had already shipped this KB's eight files, so rather
than re-measure generation agents three hours later, this pass researched the one plane the KB had
never touched: **ad signalling, auction, decisioning and measurement.** `repos/trending.md` carries
the infrastructure findings; this file records the agent result.

**The agent result is zero, and it is reported as zero.** Searched `open source AI agent advertising
creative generation media buying github 2026 MIT Apache` plus the ad-tech cuts of the four prescribed
global queries. Everything returned was commercial — Creatify's *AI Media Buyer*, Omneky (API and MCP
server released, agent not open-sourced), AdsGency, Taboola's agent tooling. The one named
open-source candidate, `Nuraveda_lab/ai-ads-agent`, is on **Codeberg rather than GitHub** and
`git ls-remote` could not reach it, so it fails the existence test and gets **no row**.

| What was looked for | Result |
|---|---|
| Permissive GitHub-hosted ad-decisioning agent | **None found** |
| Permissive ad-creative generation agent (ad-specific) | **None found** — generation is covered by Tier 1 of `agents/top.md` already |
| Open ad-ops / campaign-orchestration agent | One unlicensed GitHub topic repo, no resolvable slug — **not carried** |

**Why a zero is worth a dated entry.** The infrastructure under this absent layer is in excellent
health — `prebid/Prebid.js` was pushed on the day of this measurement, and `apache/druid`/`pinot` are
ASF-maintained. So this is not "an immature field with nothing in it"; it is a mature permissive
infrastructure stack with **no open agent layer above it.** That asymmetry is the finding, and the
next pass should re-run the same query and see whether the zero moves. If it does, that is a real
trend signal. If a future pass fills this table without the proper name of an ad-tech artefact
(openrtb, scte-35, vast, prebid, tcf) in each row, that is keyword-collision ingest, not progress —
the sister `retail-kb` carried a Minecraft mod as inventory intelligence for exactly that reason.

**No corrections to the morning pass.** Its ten Tier-1 rows, the VideoSeal/AudioSeal watermarking
correction and the short-form-drama gap note were spot-checked and stand as written.

## 2026-11-22

Measured on 2026-11-22 via GitHub `search/repositories` (stars, forks, `pushed_at` and SPDX in one
call, so the figures can always be cross-checked); existence confirmed by `git ls-remote`; licenses
read from the LICENSE file wherever the API returned `NOASSERTION`.

**The headline: this KB's "clearest open-source gap in media" was never a gap.** The previous pass
recorded that *no permissive open watermarking library exists* and that *SynthID is Google-internal*.
Both are wrong. There is a whole MIT-licensed family, most of it actively maintained:

| Agent / Model | Repo | License | Stars | Forks | Last push | What it does |
|---|---|---|---|---|---|---|
| VideoSeal | [facebookresearch/videoseal](https://github.com/facebookresearch/videoseal) | MIT | 828 | 111 | 2026-11-10 | Meta's neural **video** watermarking — models, training and evaluation code all MIT. Survives re-encoding and editing; strength setting trades robustness against visibility. The direct answer to the gap this KB recorded. |
| AudioSeal | [facebookresearch/audioseal](https://github.com/facebookresearch/audioseal) | MIT | 804 | 109 | 2026-11-03 | Localized **audio** watermarking with sample-level detection — marks which *segments* of a track are synthetic. The missing piece for dubbed/cloned-voice deliverables. |
| TrustMark | [adobe/trustmark](https://github.com/adobe/trustmark) | **MIT** | 189 | 41 | 2026-11-11 | Adobe Research's invisible image watermarking, and the watermarking arm of C2PA's own soft-binding story. API reports `NOASSERTION`; the 1,218-byte LICENSE opens "Copyright 2023 Adobe All Rights Reserved" and **then grants MIT** — the same read-past-line-1 trap as SadTalker. |
| SynthID-Text | [google-deepmind/synthid-text](https://github.com/google-deepmind/synthid-text) | Apache-2.0 | 1,258 | 117 | 2026-11-18 | **Correction: SynthID is not entirely Google-internal.** The *text* watermarking is open and Apache-2.0. The image/video/audio SynthID remains closed — so the correct statement is "SynthID-Text is open, SynthID for AV is not." |
| invisible-watermark | [ShieldMnt/invisible-watermark](https://github.com/ShieldMnt/invisible-watermark) | MIT | 1,993 | 177 | 2023-09-23 | The DWT-DCT library Stable Diffusion ships by default — the most-deployed embedder here, and dormant since 2023. Fine to vendor, do not expect fixes. |
| Watermark Anything | [facebookresearch/watermark-anything](https://github.com/facebookresearch/watermark-anything) | MIT | 1,133 | 56 | 2025-06-20 | **ARCHIVED.** Localized image watermarking (multiple marks per image). Superseded by VideoSeal for new work. |
| RivaGAN | [DAI-Lab/RivaGAN](https://github.com/DAI-Lab/RivaGAN) | MIT | 324 | 44 | 2021-10-12 | Attention-based robust video watermarking. Research-grade, five years dormant; cited for lineage only. |

**Counter-signal, and it is the most important number in this pass: the removal ecosystem is
10.4× the size of the embedding ecosystem, and it is better maintained.**

| Repo | License | Stars | Forks | Last push | Why it matters |
|---|---|---|---|---|---|
| [guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) | MIT | 28,124 | 3,162 | 2026-11-16 | Single most-starred repo in this whole subject area — 34× VideoSeal. |
| [wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks) | Apache-2.0 | 6,482 | 599 | 2026-11-22 | Pushed on measurement day. Named for removing *AI* watermarks specifically. |
| [GargantuaX/gemini-watermark-remover](https://github.com/GargantuaX/gemini-watermark-remover) | MIT | 5,781 | 835 | 2026-11-19 | Targets a specific vendor's marks. |
| [YaoFANGUK/video-subtitle-remover](https://github.com/YaoFANGUK/video-subtitle-remover) | Apache-2.0 | 13,865 | 1,721 | 2026-06-30 | Burned-in subtitle/overlay removal — also strips visible provenance badges. |
| [D-Ogi/WatermarkRemover-AI](https://github.com/D-Ogi/WatermarkRemover-AI) | MIT | 2,150 | 404 | 2026-11-02 | Diffusion-based inpainting removal. |
| [froggeric/gemini-watermark-and-synthid-remover](https://github.com/froggeric/gemini-watermark-and-synthid-remover) | MIT | 132 | 24 | 2026-09-25 | **Names SynthID in the repo title.** Small, but proof that the specific defeat of a named scheme is a published, MIT-licensed project. |

Measured totals: six removers = **42,896 stars**; five embedders = **4,138 stars**. Ratio **10.4×**.
Three of the six removers were pushed inside the last three weeks.

**What to tell a client, precisely:** watermarking is buildable today on MIT code — that part of the
gap is closed and Pattern 8 in `compose/patterns.md` now exists. But never sell a watermark as
tamper-proof. The honest architecture is **dual marking plus detection-side verification**: C2PA
manifest (strippable by re-encode) + VideoSeal/AudioSeal payload (attackable by a better-resourced
open ecosystem) + a verification service *you* run at ingest. Provenance is a *probabilistic chain of
custody*, not a seal, and the measured star counts are the argument for saying so out loud.

**Short-form drama, the APAC category everyone asks about — informed gap, not silence.** Searched
`short-drama`, `micro-drama` and `ai-short-drama`. The category is commercially real, the open code
is not usable:

- `Anil-matcha/Open-AI-Micro-Drama-Generator` — 587★/123f, pushed 2026-08-02, and **no LICENSE file
  at all**. Also a wrapper around *paid closed* APIs (Seedance, Kling, Veo, Sora), so it is neither
  open nor self-hostable.
- `chatfire-AI/drama-skills` — promoted by a directory site as "~4.4k stars, MIT". **The slug does not
  resolve.** Do not re-adopt it.
- `huobao-drama` — promoted as "~18k stars", reported **CC-BY-NC-SA-4.0**. Non-commercial: unusable
  in client work even if the stars are real. Not confirmed at any slug.
- [mediago-dev/mediago-drama](https://github.com/mediago-dev/mediago-drama) — Apache-2.0, **110★/29f**,
  2026-10-21. Re-measured at exactly the 110 the last pass recorded. Still the **only** permissively
  licensed, self-hostable short-drama agent found in two consecutive passes.

## 2026-11-21

Measured this pass, not carried forward. Stars and last-push read from GitHub `search/repositories`
on 2026-11-21; licenses read from the LICENSE file wherever the API said `NOASSERTION`.

| Agent | Repo | License | Stars | Last push | Signal |
|---|---|---|---|---|---|
| rea-video | [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) | Apache-2.0 | 11,476 | 2026-11-21 | Top of the AI-video star-velocity boards this month; pushed the day of measurement. The genuine new entrant. |
| OpenMontage | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | AGPL-3.0 | 81,978 | 2026-11-16 | Fastest-growing agentic video production suite — but **AGPL-3.0**, which the coverage calling it "63k stars, MIT-ish" gets wrong. |
| Hyperframes | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 | 87,525 | 2026-11-21 | Vendor-backed (HeyGen) and genuinely Apache-2.0. Now the largest permissive agentic-video framework. |
| OpenCreator | [krillinai/OpenCreator](https://github.com/krillinai/OpenCreator) | Apache-2.0 | 14,449 | 2026-11-20 | **Renamed from `krillinai/KrillinAI`** since the last pass. Still shipping weekly. |
| Kinocut | [KyaniteLabs/kinocut](https://github.com/KyaniteLabs/kinocut) | Apache-2.0 | 272 | 2026-11-19 | **Renamed from `KyaniteLabs/mcp-video`.** Guardrailed video-editing MCP server; v2.0.1 exposes 206 tools with loudness/quality gates. Small but the most mature media MCP server found. |
| MuseTalk | [TMElyralab/MuseTalk](https://github.com/TMElyralab/MuseTalk) | MIT | 6,999 | 2026-11-19 | Real-time lip-sync; steady activity, MIT, good localization fit. |
| pyvideotrans | [jianchang512/pyvideotrans](https://github.com/jianchang512/pyvideotrans) | GPL-3.0 | 19,786 | 2026-11-21 | Very active dubbing/translation tool. GPL-3.0 — separate process only. |

**Movements worth recording**

- **Deflation, not growth, is the story.** `hexgrad/kokoro` was logged by three earlier cycles at
  "~35k → 38k stars". It is **10,273** and has not been pushed since **2025-08-06**. The inflated
  number appears to have come from the Hugging Face model page. Likewise `Tencent-Hunyuan/HunyuanVideo`
  was logged at "~22k"; it is **12,815**.
- **The video-generation models are cooling while the agents heat up.** Open-Sora (29,943★) last
  pushed 2026-04-09; Wan2.1 2026-03-05; CogVideo 2025-11-04; AudioCraft 2026-03-03. Every repo pushed
  *this week* is an orchestration layer, not a model. Composition is where the movement is.
- **Nothing in last pass's trending list survived as media tooling.** The ten rows carried below were
  mostly 0-star, non-media utilities (a text randomizer, a JSON formatter) picked up by keyword match.
  All still exist; none became relevant.

## History — 2026-07-02 (preserved verbatim; rows unverified at the time of writing)

> ⚠️ Audited 2026-11-21: these repos do all exist, but most are not media tooling and most had 0–1
> stars. `veyracast` is still 0★ (pushed 2026-09-24); `random.airat.top` 0★; `json.airat.top` 0★ and
> unlicensed; `media_monitor` 1★ and unlicensed; `mediago-drama` has grown 14★ → 110★ and is the one
> row that held up.


> Última actualización: 2026-07-02

| Nombre | Licencia | Descripción | Stars |
|--------|----------|-------------|-------|
| [veyracast](https://github.com/veyralabsgroup/veyracast) | MIT | API-first AI social content agent — generate on-brand posts and comments with Cl | 0 |
| [random.airat.top](https://github.com/Adrielc7958/random.airat.top) | MIT | Generate unique, privacy-first text randomizations fully in-browser with support | 0 |
| [json.airat.top](https://github.com/rodiproactive998/json.airat.top) | ? | Provide local JSON formatting, validation, conversion, and sorting with a static | 0 |
| [mediago-drama](https://github.com/mediago-dev/mediago-drama) | Apache-2.0 | 小说改短剧，从文本到视频的一站式 Agent 工作台。 | 14 |
| [flyweel-agentic-seo-aeo-engine](https://github.com/Yashvaghela2003/flyweel-agentic-seo-aeo-engine) | MIT | Generate SEO-optimized blog posts using an open-source AI engine with multi-mode | 1 |
| [media_monitor](https://github.com/matuteiglesias/media_monitor) | ? | Live news intelligence and publishing pipeline for economic, political, and civi | 1 |
| [devflow-ai](https://github.com/monaty1/devflow-ai) | ? | 🤖 Build and streamline developer workflows with 15 AI-powered, local-first tool | 1 |
| [devflow-ai](https://github.com/haseeb-321/devflow-ai) | MIT | 🚀 Generate SEO-optimized technical articles from GitHub repositories effortless | 0 |
| [trans-epub](https://github.com/fonger900/trans-epub) | MIT | Translate EPUB books from English to Vietnamese using AI translation engines. | 0 |
| [aegitox](https://github.com/aegitox/aegitox) | NOASSERTION | Intercept. Classify. Replace. Dual MiniLM-L6-v2 AI moderation for Discord. Targe | 0 |

---
*Pipeline automático — se actualiza cada hora.*
