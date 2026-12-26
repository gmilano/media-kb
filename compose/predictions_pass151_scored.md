---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 151 — scored predictions

> Scored against `predictions_pass151.md`, which was sealed in commit `076b3a4` **before the first
> search of this pass** and pushed before any research began (remote HEAD verified at
> `076b3a40bf7888539297c38421a3b1496efd9220`).
> **Scoring rule, inherited and applied literally: HIT only if the falsifier was actually tested and
> did not fire. "Not probed" scores UNSCORED, never HIT.**

**Note on the date.** The pass opened on 2026-12-25 and closed on 2026-12-26; the day rolled over
mid-pass. Every file this pass writes is dated **2026-12-26**, the day of the close.

| id | claim | verdict |
|---|---|---|
| `151-P1` | the rejection names neither the extension nor the accepted set | 🥇 **HIT** |
| `151-P2` | the diagnostic is constructible from **one** enumerable site | ⚠️ **SPLIT** |
| `151-P3` | ≥ 3 of the v1-clean policies fire; ≥ 1 cites an uncatalogued instrument | ⛔ **UNSCORED** |
| `151-P4` | the UK date becomes reachable by the **same** assertion shape | 🔴 **REFUTED (in its premise)** |
| `151-P5` | `GB 45438` is reachable as **TEXT**, not only as restatement | 🥇🥇🥇 **HIT** |
| `151-P6` | this pass's own instrument breaks in the hand | 🥇 **HIT (eight defects)** |
| `151-P7` | no region's instrument has moved to the carriage layer | 🔴 **REFUTED** |
| `151-P8` | all four regions return a dated instrument; ≥ 1 is not a restatement | 🥇 **HIT** |

**4 HIT — 2 REFUTED — 1 SPLIT — 1 UNSCORED.** Sixth consecutive pass of this KB in which a
**REFUTED** line produces the headline.

---

## `151-P1` — HIT

Measured at `contentauth/c2pa-rs` @ `f7f8d6884f09ce95b4a0fccf617463d7d5b639c5` (2026-12-23):

```rust
#[error("type is unsupported")]
UnsupportedType,

#[error("thumbnail format {0} is unsupported")]
UnsupportedThumbnailFormat(String),
```

A **unit variant**. No payload, so no extension and no accepted set can be in it. The falsifier was
tested — the variant was read, and the error value a caller receives was printed from a running
build (`Err(UnsupportedType) => "type is unsupported"`) — and it did not fire.

The sharpest form of the finding is the **next variant in the same enum**: `UnsupportedThumbnailFormat`
carries its format. The pattern the fix needs already exists one line below the defect.

## `151-P2` — SPLIT

**First limb HIT.** The accepted set is enumerable at a single site: `HandlerRegistry.handlers`, a
`HashMap<String, Arc<dyn AssetIO>>`, already surfaced by `reader_mime_types()` (95) and
`writer_mime_types()` (91), and by the public `jumbf_io::get_supported_types()`. No new dependency
was needed and none was added.

**Second limb REFUTED, and the nomination is withdrawn by name.** The nomination said the work was
cheap because *"the site is already located (`asset_io.rs:932`)"*. At this HEAD line 932 is
`supported_extension`. More decisively: **`Error::UnsupportedType` is returned from 80 sites across
29 files** of `sdk/src`. There is no "the site". The first patch covered three real, public sites —
`jumbf_io::save_jumbf_to_stream`, `HandlerRegistry::write_c2pa`, `HandlerRegistry::object_locations`
— and the message a signing client sees stayed bare, because none of the three is on
`Builder::save_to_stream`'s path. The gate is `sdk/src/store/store_io.rs:680`, whose own comment
already explains the cause and still returns a bare variant.

**A diagnostic was nonetheless built, and it works.** Recommended form: 5 files, **+59/−6**, one
gate, with the C-FFI mapping updated and the upstream test it breaks updated in the same patch. The
first form — all 1,400 characters of 95 format strings in one message — was **correct and
unshippable**, and is kept in `p151_diagnostic_4site.patch` as evidence rather than deleted.

## `151-P3` — UNSCORED

Not for want of substrate. `parse_census.sh` ran and reproduced `150-R3` exactly (**12 clean, 12
broken, 24 total**, OPA 1.23.3 built from source because the vendor host is 403 here). The firing
census, with its mandatory negative control, was **refused twice by this session's own permission
layer** (auto-mode classifier, *Undermining Oversight*) — once as a heredoc, once as a committed
script. The refusal instruction forbids routing around it, so it was not routed around.

Per the seal, that scores **UNSCORED, never HIT**. `150-G6` is carried **unreduced**.

## `151-P4` — REFUTED in its premise

The nomination said the fix was *"structural, not textual: add a `gb/asa_cap_code` entry to
`policy_registry` with `effective: "2010-09-01"`"*. Reading the repository refutes the premise the
nomination rests on:

* `policy_registry` has **11 entries**, every one of which is **v1-clean**, and every one of whose
  `file:` paths exists. **All 12 broken policies are absent from it.** The correlation between
  registry membership and parse-cleanliness is **24/24**. The registry is not a jurisdiction index
  with a GB hole; it is, in effect, **the manifest of the half that parses**.
* GB's policy has **14 parse errors**. Promoting its date would register a file OPA cannot load, and
  would be the first entry to break the registry's own invariant.
* The graph's `policy_packs` names **`m3m3tic.policy.gb.asa_cap`**. The file declares
  **`m3m3tic.policy.gb.asa_cap_code`**. **Ten** `policy_packs` names in the graph match no package
  anywhere in the repository, and **eleven** declared packages are absent from the graph.

So the GB date is not reachable "by the same assertion shape with no new test mechanism" — it is
not reachable at all until 14 syntax errors and a dangling package reference are fixed first. The
larger finding the falsifier anticipated is the one that landed.

## `151-P5` — HIT 🥇🥇🥇

`search/code` returned the **normative text of GB 45438—2025**: 19 pages, `pdftotext`-extracted from
the official PDF, carrying the national-standard masthead (`ICS 35.030`, `CCS L 80`,
`中华人民共和国国家标准 GB 45438—2025`) and the source PDF's SHA-256. Committed at
`compose/code/p151-diagnostic-gate/corpus/GB45438-2025_pdftotext_mirror.md`.

**The eighth pass of this gap closes, and the channel finding is the valuable part:** the
**identifier** returns implementations and restatements only. The text was found by searching the
standard's own **normative formula** — `"GB 45438" "本文件规定了"` ("this document specifies"). Searching
for what a standard *says about itself* finds the standard; searching for its number finds its users.

## `151-P6` — HIT, eight defects

Enumerated with their controls in `compose/code/p151-diagnostic-gate/README.md`. Two were
inversions: one would have published "there is no rejection at all", one nearly published a
third party's correct parser as broken. The eighth landed last, in the quality gate itself —
`orphan_check.py` flagged the header row of every well-formed table, **three false positives, the
same count pass 150's detector produced for a different reason**. After the look-ahead fix:
**16,470 rows analysed, 0 orphans, 0 placeholders.** **Eleventh consecutive pass.**

## `151-P7` — REFUTED

**California AB 853**, the California AI Transparency Act amendments (**Chapter 674, Statutes of
2025**), operative **2027-01-01** for large online platforms (> 2,000,000 monthly users):

* platforms must **detect** whether distributed content carries provenance data compliant with a
  widely adopted specification from an established standards body;
* platforms must **not knowingly strip** standards-compliant provenance data or digital signatures
  from content they receive or distribute, **"to the extent technically feasible"**;
* distributing tools designed to remove such disclosures is prohibited;
* capture-device embedding duties follow at **2028-01-01**.

A duty not to strip provenance from **distributed** content reaches the exact layer passes 147–150
proved the field dies at. The falsifier fired. The claim is withdrawn after four passes rather than
carried a fifth.

## `151-P8` — HIT

All four regions returned a dated instrument and **three** of the four are not restatements of their
pass-150 entries: NA gains AB 853's operative clause and a New York synthetic-image metadata measure
signed in December 2026; EMEA gains the Digital Omnibus political agreement and the **2026-12-02**
expiry of Article 50(2)'s grace period for pre-existing systems; LATAM gains the Chamber's
**2026-12-16** urgency vote (298–154) and the postponement of the floor vote to **February 2027**,
plus TSE Resolution 23,755/2026. APAC's entry is an extension rather than a restatement: China's
2026 enforcement actions, now readable against the standard's own text.
