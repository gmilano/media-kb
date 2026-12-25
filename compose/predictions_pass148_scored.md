---
industry: media
region: Global
updated: 2026-12-25
---

# Pass 148 — predictions scored

> Scored against `predictions_pass148.md`, sealed in its own commit (`136bfd0`) **before the first
> search of this pass**. The seal's own scoring rule is applied literally: **a prediction is HIT only
> if its falsifier was actually tested and did not fire; "not probed" scores UNSCORED, never HIT.**

| id | Claim | Verdict |
|---|---|---|
| `148-P1` | Preserving an unknown top-level box through a permissive packager is **< 200 lines** | ✅ **HIT** (87) — **and commercially wrong** |
| `148-P2` | **No** open-source implementation of Korea's AI Basic Act labelling duty exists | 🔴 **REFUTED** |
| `148-P3` | ≥ 2 **further** verbatim statutory passages carry no resolvable source | ✅ **HIT** (3) |
| `148-P4` | **No** LATAM instrument in force binds a party to an AI label | 🔴 **REFUTED** |
| `148-P5` | The packager still contains **zero** genuine provenance tokens, read by path | ✅ **HIT** |
| `148-P6` | This pass's own instrument breaks, caught by its own control | ✅ **HIT** (five defects) |
| `148-P7` | The packager will **not** be built; `P1` scored as a diff or not at all | ✅ **HIT as declared** |

**4 HIT · 2 REFUTED · 1 HIT-as-declared.**

---

## `148-P1` — HIT on the letter, and the letter was the wrong question

**Sealed:** *"Teaching a permissive packager to preserve an unknown top-level box through packaging is a
change of UNDER 200 lines."* Falsifier, two limbs: the change exceeds 200 lines, **or** the architecture
forbids carrying an unknown top-level box at all.

**Neither limb fired.** The patch is **84 insertions / 3 deletions across 8 files = 87 changed lines**,
`git apply --check` clean against `shaka-project/shaka-packager@8dbaa5a`. And the architecture does not
merely permit it — **the packager already does exactly this for two box classes**
(`ColorParameters::raw_box`, `ProtectionSystemSpecificHeader::raw_box`), with the word *"preservation"*
in its own comment at `box_definitions.cc:1494`. The patch is the **third instance of the project's own
pattern**.

🔑 **And then the asset was run, and the prediction's whole purpose collapsed.**

| # | Asset | `validation_state` |
|---|---|---|
| 1 | Signed original | **Valid** |
| 2 | After packaging | *no JUMBF data found*, **exit 0** |
| 3 | Box restored **verbatim** — what the patch does | 🔴 **Invalid**, `assertion.bmffHash.mismatch` |
| 4 | **Control** — restore with **no** repackaging | **Valid**, `cmp`-identical to #1 |

The claim carries a **BMFF hash assertion over the box structure**, and packaging rewrites that
structure by definition. **Byte-preservation is necessary and not sufficient.** The sidecar is the
correct architecture and the reason is now measurable: *a provenance claim cannot cover bytes that do
not exist yet.*

📌 **Seventh consecutive pass whose headline comes from a line that did not survive contact — and the
first where the line was CONFIRMED and still produced the reversal.** The lesson is not that the
prediction was wrong. It is that **a prediction about cost cannot settle a question about correctness**,
and this KB sealed the cheap question.

## `148-P2` — REFUTED, and far more broadly than Korea

**Sealed:** *"There is no open-source implementation of Korea's AI Basic Act labelling requirement
anywhere."* **The falsifier fired.** `johncrestani1/m3m3tic` — **Apache-2.0** (10,768 B, badge agrees),
**0★**, pushed 2026-07-23, HEAD `1dd747d0d5aa` — ships
`policies/kr/ai-basic-act-2026.rego`, an Open Policy Agent policy in `rego.v1` with `is_ai_generated`
and `is_deepfake` predicates keyed on audience geo `KR`.

🥇 **And Korea is not the point.** The same repository carries
`policies/cn/deep-synthesis-ai-labeling.rego` and `policies/eu/ai-act-article50-2026.rego` across **20
jurisdictions**. **Three of this KB's four regions have the duty implemented as executable code, in one
repository with zero stars.** **Second consecutive pass in which the plane's best implementation is
invisible to a popularity-ranked census** — pass 147's was at 3★.

🔴 **Audit it, do not adopt it:** its header declares *"Effective: 2026-01-01"* where the Act applied
from **2026-01-22**. **21 days wrong, in the field a compliance engagement is priced on.**

🔴 **A separate correction to this KB falls out of the same probe.** Pass 147 published a **"Korean
cliff of 2027-01-22"** and nominated it as the plane's most precisely dated commercial event. Measured:
the Act applied **2026-01-22**; what ends around January 2027 is a **Ministry-announced grace period**;
and multiple analyses read the labelling duty as **not among the Article 43 violations carrying
administrative fines at all**, with the reading **unsettled**. **This KB was about to sell a deadline it
had wrong.**

## `148-P4` — REFUTED by the most specific instrument on the plane

**Sealed:** *"No LATAM jurisdiction has an in-force AI-content labelling instrument on the delivery or
metadata limb."* **Brazil's TSE Resolução nº 23.610/2019 as amended by nº 23.732/2024, art. 9º-B** is in
force and binds whoever is responsible for electoral propaganda using AI-generated synthetic content —
**specifying the label's form per medium**: a notice at the start of audio, a **`rótulo` (marca d'água)
plus `audiodescrição`** on static images, an equivalent in video. Deepfakes of candidates are prohibited
outright.

🥇 **The EU demands machine-readable marking and names no standard; Brazil names the artefact, the
medium and the placement.** 🥇 **It is also the only AI-labelling rule in any region that requires
AUDIODESCRIPTION.** 🔴 **Precision, so the refutation is not overstated:** it is a **visible** mark, not
embedded metadata, and it is confined to **electoral propaganda** — so `147-G4` **narrows and does not
close**, and `148-R6` is recorded: **a media-shaped census is not coverage of a labelling duty.**
**Four passes missed this by looking in the right subject and the wrong statute book.**

## `148-P3` — HIT, and the debt splits into two tiers

Predicted ≥ 2 further unsourced verbatim passages; **3 were found**, so the falsifier did not fire. But
they are not one defect:

- **Tier 1, unattributed** (names no document): **1 case** — the India 1983 Rules quotation, **now
  paid**. `search/code` on *"Curator of the National Film Archive of India"* returns **exactly one**
  repository: `sushant354/lawsofindia` @ `35e80cd2776297fc6077e29c0f7390f5487f354a`, path
  `xml/central/The_Cinematograph_Certification_Rules_19831_9685550.xml`, **130,285 B** — *the exact byte
  count this KB recorded when the text was first read*, which ties both readings to one artefact. All
  three quoted passages verify verbatim at that commit, one occurrence each. **The quotation was
  genuine; the defect was auditability.** 🔴 Licence note now attached: the mirror is **GPL-3.0**, 2★,
  **last pushed 2016-07-08**.
- **Tier 2, attributed but unresolvable** (names the instrument, gives nothing to resolve it with):
  **≥ 3 cases** — a right-of-reply clause at `market.md:8118`, a PSE-testing clause quoted from *"the
  same document"* at `trends.md:6963`, and a Portuguese fragment of **Lei 9.610/1998 art. 5º XIII** at
  `trends.md:16110`.

📌 **A count would have merged two defects needing different fixes.** Tier 1 is a research failure;
tier 2 is a formatting rule.

## `148-P5` — HIT, and sharper than sealed

`git grep` on `HEAD` (**not** the working copy, which this pass's own patch had already contaminated),
classified **by path** rather than counted (`147-R4`): **zero paths** for `c2pa`, `C2PA`, `jumbf`,
`JUMBF`, `content credentials`, `provenance`, `Provenance`, `contentauth`. 🥇 **But `FOURCC_uuid =
0x75756964` is declared at `packager/media/base/fourccs.h:172` and appears nowhere else.** **The
packager has a name for the box that carries every C2PA manifest and no code that touches it**, and the
loss is one `else` branch at `mp4_media_parser.cc:466`.

## `148-P6` — HIT, five defects, two of them in the patch

**Eighth consecutive pass.** Declared in the seal precisely so it could not afterwards be presented as a
planned demonstration.

1. **The patch used a flag it never defined** (`FLAGS_preserve_opaque_top_level_boxes`). Caught by
   grepping the patch for its own symbols.
2. **The patch's dataflow was severed one hop short of the writer** — nothing ever filled
   `Segmenter::opaque_boxes_`, so it would have preserved **nothing**. Caught by tracing producer →
   carrier → consumer instead of checking that each *end* existed.
3. **The probe failed to compile twice** (`Reader::with_file` needs the `file_io` feature;
   `Context::signer()` already returns `&dyn Signer`), then **403ed at the proxy** reaching
   `timestamp.digicert.com` — and setting `tsa_url = ""` is rejected as *"internal error (empty
   string)"*, so the key must be **deleted**.
4. **The citation sweeper ran at 70 % false positives**, and its first version was **blind to inline
   quotations — where every genuine hit turned out to live.**
5. 🥇🥇 **The sweeper then caught its own author.** Re-run after the India debt was paid, it flagged a
   **new** tier-2 hit: the ACT issue-paper quotation **this pass had just written**. Fixed in place, and
   flagged **again** until the `https://` scheme was added, because a scheme-less host path fails the
   instrument's own definition of resolvable. **10 hits before, 9 after.**

🔑 **Both patch defects passed `git apply --check`.** A patch that applies is not a patch that works, and
**both versions ship side by side** in `compose/code/p148-packager-gate/` so the difference is readable.

## `148-P7` — HIT as declared, and the limit is stated rather than dressed up

The seal said in advance: `shaka-packager` is C++/Bazel/CMake, **it will not be built here**, and
`148-P1` is to be scored by **writing the patch as a diff against real line numbers** — explicitly
*"so that a code-read is not later presented as an execution result."* That is exactly what happened.
🔴 **The patched packager has never been run.** What *was* run, end to end on a real asset with a
control, is the thing the patch was for — which is why the pass has a verdict at all.

---

## What the seal got right about method, and what it missed

**Right:** declaring the channel and the scoring rule before the numbers. Both patch defects, the
sweeper's false-positive rate and the self-inflicted citation debt were caught because the controls were
written into the plan rather than bolted on after a surprising result. **The `148-P7` clause in
particular did its job** — it made the unbuildable target a *stated limit* instead of an
after-the-fact excuse.

**Missed:** 🥇 **the seal priced the work and did not test the premise.** `148-P1` asked *how big is the
patch* when the question a client actually asks is *does the output comply*. The patch was 87 lines and
the answer was no. **Six passes of this KB have now been spent on the AI-labelling plane; the thing that
settled it was one asset, one SDK built from source, and a control** — and the control is what made the
result admissible, not the measurement.
