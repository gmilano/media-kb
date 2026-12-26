---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 156 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single search result or a single byte of experimental output from this pass. Scored
> in `predictions_pass156_scored.md` at close. Pass number measured from the repository
> (`predictions_pass155*` is the newest and it has a `_scored` twin, so 155 is CLOSED), not from
> `rotation.json` — whose `last_status` still describes **healthcare pass c52** and whose conventions
> (Spanish, `pase cNN`, `## PNNN`, five regions in one case and four in another) are explicitly not
> this KB's. Local series read from the files, not from the rotation field: next **Pattern 451**,
> next **Trend 652**, next noise id **`#429`** (local maximum `#428`).

**Plane: EXECUTION #15 — THE REAL REPORT.** Taken from this KB's own **nomination 2 for pass 156**,
not nomination 1, and the reason is a measurement rather than a preference — see immediately below.
Nominations 1, 3 and 4 run as the cheap secondary planes.

## Why nomination 1 is NOT this pass's plane, decided before searching

Nomination 1 was ranked 🥇🥇🥇 and its sealed prediction was: *"a further amendment to
令和四年総務省令第三十九号 is promulgated **between 2027-01-01 and 2027-03-01**"*. Today is
**2026-12-26**. **The prediction window opens in six days and closes in sixty-five.** Its falsifier —
"the Act commences with its subordinate legislation mis-referenced" — cannot fire until
2027-03-01 either. A pass spent on nomination 1 can return exactly one fact, *not yet*, and would
then have to score its own headline prediction as unresolved by construction.

**This is a defect in how this KB writes nominations, and it is recorded as such: a nomination whose
falsifier lies outside the pass window is not a plane, it is a diary entry.** Nomination 1 is
therefore demoted to a **two-probe negative check** (`156-P3`) and the finding this pass can
actually own is nomination 2, which pays **`G66-7` at 45 passes** and whose input — a published
document — exists today or is overdue today.

## Measured BEFORE sealing, and therefore NOT predictions

1. 🥇 **`pdftotext` is PRESENT** (`/usr/local/bin/pdftotext`), and so are **`pandoc`** and
   **`xmllint`**. Seven consecutive passes recorded the media-tooling census and **not one of them
   probed for a document-extraction tool**, because every previous plane was a container problem.
   The first plane whose input is a *published document* finds the extractor already installed.
   This is `149-R1` inverting a **second** time, on the second consecutive plane that needed a
   non-media runtime, and it is a pre-seal fact, not a finding.
2. **Still ABSENT, an eighth consecutive pass:** `MP4Box`, `mp4info`, `mp4fragment`, `gpac`,
   `shaka-packager`, `packager`, `exiftool`, `opa`, and the `sqlite3` CLI. Newly probed and absent:
   `xmlstarlet`.
3. **PRESENT:** `ffmpeg`/`ffprobe`, `python3` **3.13.18** with `jsonschema` **4.26.0** and SQLite
   **3.55.0** via the module, `node` **v22.24.0**, `npm`, `php` **8.3.6**, `composer`, `cmake`,
   `make`, `gcc`, `jq`, `gh`, `git`, `curl`.
4. **What this KB already holds on this plane and will not re-present as new:** that the in-force
   Act has **six** items and the seventh arrives **2027-03-01** (`155-R1`); that the amendment
   **inserts at 5 and renumbers 5→6, 6→7** (`155-R2`); that the real specification is **art. 18 of
   令和四年総務省令第三十九号**, which expands six headings into **42 leaves** and adds a filing
   deadline of **two months after the publication year ends** and a **machine-readability** mandate;
   that **19 of 42 leaves** carry 区分 and the AI appeal/reversal counts are deliberately exempt;
   that the Commission's platform maps **13 of 42 leaves (30 %)**; that its software is **GPL-2.0**
   and its data **CC BY 4.0**; and that the 指針 was **決定 2026-12-15**. None of that is a
   prediction and none of it will be rediscovered.
5. **Channel facts carried, not re-derived:** statute hosts **NXDOMAIN**, not 403 (`155-R9`);
   `WebFetch` fails for non-allow-listed hosts and `WebSearch` works; `gh api repos/{owner}/{repo}`
   is refused outside the attached set while `search/code` with a `repo:` qualifier reaches it
   (`148-R4`); `curl -sI` is not a verifier here.

## Predictions

| id | claim | falsifier |
|---|---|---|
| `156-P1` | 🥇 **At least one designated provider's Article 28 publication is publicly retrievable this pass** — the six-item form is already in force, so reports exist or are overdue | none retrievable — in which case the duty in force is **unobserved in the wild**, which is a harder finding than a passing validator |
| `156-P1a` | 🥇 **The retrieved publication is not a structured serialisation**: it is a PDF, an HTML table or a web page, and satisfies 電子情報処理組織により判読できる in letter while defeating it in purpose | it is JSON/XML/CSV — which would make Japan's machine-readability mandate self-executing and kill the premise of Pattern 448 |
| `156-P2` | **`validate.py` fails a real report on ≥ 1 of C3/C4**, and specifically on the **区分** obligation, because partitioned counts are the expensive part | a real report passes clean — which makes the **validator** the artefact rather than the finding |
| `156-P2a` | **A real report cannot be fed to `validate.py` without a transcription step**, so this pass must build an **adapter**, and the adapter — not the validator — is where the pass's own instrument defects will land | the report ingests directly |
| `156-P3` | **No amendment to 令和四年総務省令第三十九号 has been promulgated as at this pass** (`155-G2`), so art. 18 still cites 第一号…第六号 and 第七号 zero times; recorded as *not yet*, with the window stated | an amendment already exists — the stronger result, and it would mean pass 155 inferred a vehicle that had already departed |
| `156-P4` | **No Japanese instrument — Act, ordinance or 指針 — names a serialisation** for the Article 28 report (`155-G3`) | a format is named: the most valuable row this KB could add, and Japan would be the first jurisdiction on Earth to specify a transparency-report serialisation |
| `156-P5` | **The designated-provider list under 法第二十条第一項 can be named this pass** (`155-G4`), and the count is **not** exactly 13 — because "13" rests on a single press report and designation lists move | the list is located and is exactly 13, confirming the press figure |
| `156-P6` | 🥇 **At least one of Chile, Colombia and Argentina has a binding instrument touching synthetic media in ELECTORAL or BROADCASTING law rather than in an AI statute** (`155-G1`, nomination 4), the shape Brazil already shows | all three are AI-statute-shaped, or all three remain empty |
| `156-P7` | ≥ 1 region returns **no new in-force instrument** on this plane and it is written down as a gap rather than left silent (`151-R9` honoured) | all four return one |
| `156-P8` | **This pass's own instruments break ≥ twice**, caught by controls rather than by reading | they do not — a **seventh** consecutive pass would end |
| `156-P9` | `search/code` totals on this plane remain **dominated by statute dumps and non-media material** (`152-R3`, `155-P1b` carried), so no count is reported without path classification | the hits resolve to implementations |

**On `156-P1`, which is the prediction this pass most wants to be wrong about.** If no report is
retrievable, the KB cannot test its validator and `G66-7` goes unpaid for a **46th** pass — but the
finding would be larger than the test: a duty in force, thirteen designated providers, and nothing
published. If a report *is* retrievable and passes clean, this KB's validator becomes the product.
Either outcome changes a recommendation already published, which is the only reason to spend a pass.

**On `156-P2a`.** Pass 155's own scorecard recorded that validating one's own synthetic output is
"the weakest possible test". The honest version of this plane is therefore not *run the validator*
but *build the thing that lets a real document reach it*, and to say in advance that the adapter is
the fragile part. If the pass reports zero defects in the adapter, suspect the controls first
(`155-R10`: a control that re-derives the instrument's own formula measures nothing).

**Declined in advance (`152-R0` stands, FIFTH pass).** An unattended pass may **BUILD** a
contribution and may **not PUBLISH** one. Nothing will be pushed to `contentauth/c2pa-rs`,
`digital-services-act/transparency-database`, `kissge/elaws-history` or any upstream; no issue will
be opened; `p151_diagnostic_1site.patch` stays unsent. Nothing will be reported to 総務省 or to any
designated provider, **including the art. 18 stale-reference measurement, which remains the single
most actionable thing in this KB and is left for a human for a fifth pass.** Anything built lands in
`compose/code/p156-real-report/` in **this** repository and nowhere else.
