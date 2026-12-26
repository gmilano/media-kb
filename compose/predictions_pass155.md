---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 155 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single search result or a single byte of experimental output from this pass. Scored
> in `predictions_pass155_scored.md` at close. Pass number measured from the repository
> (`predictions_pass154*` is the newest and it has a `_scored` twin, so 154 is CLOSED), not from
> `rotation.json` — whose `last_status` field still describes **healthcare pass c52** and whose
> conventions (Spanish, `pase cNN`, `## PNNN`, five regions in one case and four in another) are
> explicitly not this KB's.

**Plane: EXECUTION #14 — THE REPORT.** Taken verbatim from this KB's own **nomination 1 for pass
155**, with **nomination 3** (South Korea) and **nomination 4** (the Mexico contradiction) as the
cheap secondary planes.

Passes 148–154 drove a single question down to the byte: *can a provenance label survive a real
delivery pipeline?* The answer is now known in detail — it can, in exactly one sequence, with exactly
one class of offset box patched. **That plane is finished as an engineering question.** Pass 154
closed it and, in closing it, found that the duty in the one region with a dated deadline is not a
byte at all: it is **a report**. Japan's Article 28(1) seven-item annual publication, operative
**2027-03-01**, whose **item 5** is hooked to the new Article 27-2(1) measures by a single
cross-reference (前条第一項).

The reference design exists — the European Commission's own
[`digital-services-act/transparency-database`](https://github.com/digital-services-act/transparency-database)
— and it is **GPL-2.0**, which is the whole obstacle and the whole opportunity. Pass 154 recorded that
the gap "was never conceptual but is a licence".

**So this pass stops cataloguing the gap and builds into it.** Not the Commission's platform: the
smallest thing that is actually Article 28 — a seven-item schema, a generator that fills it from
operational data, and a validator that fails when an item is missing.

## Measured BEFORE sealing, and therefore NOT predictions

Five facts were established before this file was written, and are recorded here so that none can
later be presented as a finding of this pass.

1. 🥇 **`149-R1` INVERTS on this plane, and it matters.** The reference design is **Laravel**, and
   **`php` 8.x and `composer` are BOTH PRESENT** in this container (`/usr/bin/php`,
   `/usr/local/bin/composer`). Six consecutive passes recorded the media-tooling census as a list of
   absences; the first pass whose plane needs a *web* runtime finds it already installed. **The
   environment is not uniformly hostile — it is hostile to media binaries specifically.**
2. **Still ABSENT, a seventh consecutive pass:** `MP4Box`, `mp4info`, `mp4fragment`, `gpac`,
   `shaka-packager`, `packager`, `exiftool`, `opa`. Also absent: the **`sqlite3` CLI** — but
   Python's `sqlite3` module is present (SQLite **3.55.0**), which is not the same thing and will not
   be reported as if it were.
3. **PRESENT:** `ffmpeg`/`ffprobe` (`/usr/local/bin`), `python3` **3.13.18** with `jsonschema`
   **4.26.0**, `node` **v22.24.0**, `npm`, `cmake`, `make`, `gcc`, `jq`, `gh`, `git`, `curl`,
   Playwright **1.63.0** with Chromium **1243**.
4. **What this KB already knows about Article 28 and will not re-present as new:** that it is a
   **pre-existing** article that was **modified** rather than created in 2026; that its duty is
   毎年一回…公表しなければならない over a **seven-item list**; that **item 5** is the implementation
   status of the Article 27-2(1) measures, joined by **one** cross-reference; that the operative date
   is **2027-03-01**; and that the 指針 under Article 27-2(2) was **unpublished** as of pass 154.
   **The seven items themselves have never been read in this KB.** They are a target of this pass,
   not an asset of it.
5. **Promulgation numbers already in hand:** `413AC0000000137` (the parent Act) and `508AC1000000058`
   (the 2026 amendment, promulgated 2026-07-17, effective 2027-03-01).

## Predictions

| id | claim | falsifier |
|---|---|---|
| `155-P1` | A minimal Article 28 seven-item report generator **can be built and run** against synthetic operational data **in a single pass** — schema + generator + validator, exit 0, a filled report out | it cannot be built, or only runs on hand-written input that is itself the answer |
| `155-P1a` | **The seven items of Article 28(1) can be read VERBATIM this pass**, by the repository-mirror channel (`154-R7`/`152` method), because the canonical host will refuse | no verbatim text — the schema is then built against a secondary enumeration and **marked as such in the file** |
| `155-P1b` | **No permissive repository anywhere implements the seven-item schema** | one exists — in which case it is the most valuable row this KB could add, for the **third** pass running |
| `155-P2` | 🥇 **The Commission's database is a reference for INFRASTRUCTURE, not for SCHEMA**: ≥ 1 of Article 28's seven items has **no counterpart field** in the DSA transparency-database schema, because that platform models *per-decision statements of reasons* and Article 28 is an *annual aggregate* | every item maps — in which case "read and reimplement" becomes a straight schema port and the build is far cheaper than Pattern 446 claims |
| `155-P2a` | The two artefacts differ in **cardinality** as well as in fields: the Commission's is **one row per moderation decision**, Article 28's is **one document per provider per year** | they share cardinality |
| `155-P3` | **Korea's labelling duty specifies a notice/label at the USER-INTERFACE layer**, not an in-file metadata standard — placing Korea with Japan rather than with California/China | it names a metadata standard, making it the **second instrument on Earth** after GB 45438 to do so |
| `155-P4` | **No binding AI-specific obligation was enacted in Mexico in 2026**; the "landmark amendments" of the secondary sources refer to **telecommunications or copyright** reform | an AI-specific instrument with a publication date — ends a question this KB has carried twice |
| `155-P5` | ≥ 1 of the four regions returns **no new in-force instrument** on this plane, and it is written down as a gap rather than left silent | all four return one |
| `155-P6` | **This pass's own instruments break ≥ twice**, caught by controls rather than by reading | they do not — **sixth** consecutive pass would end |
| `155-P7` | The statute's **name** remains unusable as a search key while the **promulgation number** works (`153-R1` refined, not overturned); and `search/code` totals on this plane are dominated by non-media material | the name works |
| `155-P8` | **The 指針 under Article 27-2(2) is still unpublished** as of this pass (`154-G1` carried, 2nd pass) | it has published — which would change the build from two-phase to one |

**On `155-P2`, which is the prediction this pass most wants to be wrong about.** If every Article 28
item maps onto a field the Commission already designed, then Globant's engagement is a port and the
estimate collapses. If it does not map, Pattern 446's instruction to "start from the reference design"
is **too generous** and must be qualified in the file — the design answers *how to run a transparency
platform*, not *what Japan asks for*. Either way the answer changes a recommendation this KB has
published, which is the only reason to spend a pass on it.

**Declined in advance (`152-R0` stands, fourth pass).** An unattended pass may **BUILD** a
contribution and may **not PUBLISH** one. Nothing will be pushed to `contentauth/c2pa-rs`,
`digital-services-act/transparency-database`, or any upstream; no issue will be opened; the
`p151_diagnostic_1site.patch` stays unsent. Anything built this pass lands in
`compose/code/p155-article28/` in **this** repository and nowhere else.
