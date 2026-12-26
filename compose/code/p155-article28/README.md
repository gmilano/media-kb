# p155-article28 — Japan's Article 28 annual report, as runnable code

Built in pass 155 against **verbatim primary text**, read this pass. Nomination 1 for pass 155
asked for "a minimal Article 28 seven-item report generator". What the primary text turned out
to require is in several respects not what this KB had published, and the code encodes the
corrected version.

## Files

| file | what it is |
|---|---|
| `schema_art28.py` | the schema, two Act revisions, keyed by statutory cross-reference |
| `generate.py` | report generator + the statutory deadline rule (民法 143) |
| `validate.py` | conformance checker, 6 checks (C1–C6) |
| `renumber_check.py` | proves the Enforcement Regulation's cross-references go stale on 2027-03-01 |
| `dsa_gap.py` | maps Article 28's 42 leaves onto the Commission's DSA schema |
| `synthetic_ops.json` | synthetic operational data for one publication year (NOT real platform data) |
| `report_v2026.json`, `report_v2027.json` | generated output, both revisions |
| `test_negative.sh` | 10 negative controls — the validator must actually fail things |
| `dsa_statements_beta_migration.php` | the Commission's schema as read (GPL-2.0 repo; see licence note) |

## Run

```sh
python3 -I generate.py --ops synthetic_ops.json --revision v2027 --out report_v2027.json
python3 -I validate.py report_v2027.json --revision v2027     # exit 0
python3 -I renumber_check.py                                   # exit 1 — by design
python3 -I dsa_gap.py
./test_negative.sh                                             # 10 ok, 0 broken
```

## Sources (all read this pass; the canonical host does not resolve here)

`laws.e-gov.go.jp`, `elaws.e-gov.go.jp` and `www.soumu.go.jp` **do not resolve** in this
environment — DNS, not HTTP 403. `raw.githubusercontent.com` and `api.github.com` do. The
primary text therefore came through the repository-mirror channel:

* Act **413AC0000000137**, both revisions, from `wharfe/lex-diff` (**MIT**, 1,077 B):
  `frontend/public/data/413AC0000000137_2027-02-28_2027-03-01.json` (62,160 B), giving
  `..._20260717_508AC1000000058` → `..._20270301_508AC1000000058`.
* The **first phase** of the same amendment, `413AC0000000137_2026-07-16_2026-07-17.json`
  (18,929 B): `added 0, modified 0, deleted 0, main 0, suppl 4`.
* Enforcement Regulation **令和四年総務省令第三十九号** art. 18, from `kissge/elaws-history`
  (**no licence file**, 16★): `all_xml/504/504M60000008039_20260527_508M60000008070/…xml`
  (74,324 B), cross-read against `lexifina/japan-law` (**CC0-1.0**, 2,638 B)
  `ministerial-ordinance/internal-affairs/2022/039/art-018.md` (8,739 B).
* Act body cross-read in two independent mirrors that agree:
  `MT472562/japanese-laws` (70,497 B) and `Kohei-Wada/houritsu` (**CC-BY-4.0**, 72,693 B).

## What the primary text says that this KB did not

1. **The in-force Act has SIX items; the seventh arrives on 2027-03-01.** Both mirrors agree.
   The KB has described a "seven-item list" without distinguishing the revisions.
2. **The amendment INSERTS at position 5 and RENUMBERS the tail.** Old item 5 (self-assessment)
   becomes 6; old item 6 (ministerial catch-all) becomes 7. **Item ordinals are not stable
   identifiers.** Hence every item here is keyed by cross-reference, with ordinal as a
   per-revision attribute.
3. **Article 27's entire change is `次` → `第二十八`** — 3 characters, pure reference repair,
   because inserting 27-2 made 次条 ("the next Article") point at the wrong article. Article 28
   item 3 takes the same repair, 前条 → 第二十七条. The drafter fixed the Act's own relative
   references.
4. **The report's real specification is the Enforcement Regulation, not the Act.** Article 28
   delegates to 総務省令, and art. 18 of 令和四年総務省令第三十九号 expands 6 items into
   **42 leaves**, adds a **deadline** the Act does not state (毎公表年度経過後二月以内) and
   **two mandatory publication-method requirements**, one of which is
   **machine-readability** (電子情報処理組織により判読できるものであること).
5. **区分 (breakdown) is a PER-SUB-ITEM obligation: 19 of 42 leaves carry it, 23 do not.**
   In art. 18 para 5, sub-items 2–10 carry it and 11–23 do not. The AI-moderation *volume*
   figures (9, 10) must be broken down by reason; the AI-moderation *appeal and reversal*
   figures (12, 14, 16, 18) need not be broken down at all.
6. **Six sub-items count AI-assisted moderation explicitly** (人工知能関連技術): 9, 10, 12, 14,
   16, 18. The Article 28 report is already, in part, an AI-governance report.
7. 🔴 **The new item 5 has no implementing specification.** As of the Regulation's 2026-05-27
   revision, art. 18 cites 法第二十八条第一号…第六号 and **第七号 zero times**. So on
   2027-03-01 its two final cross-references point at the wrong items and the headline new
   duty is the only item with no prescribed content. `renumber_check.py` measures this.

## Instrument defects, recorded rather than silently fixed

* **`155-D1`** — `renumber_check.py`'s control was first written with `global ORDINANCE_CITES`
  after the module dict had already been read in the same function: `SyntaxError`, caught by
  the interpreter before any result existed. Rewritten to pass `cites` as a parameter, which
  is also the only honest form — mutating module state and restoring it would have left the
  clean run and the red run sharing a variable.
* **`155-D2`** — the deadline was first computed as the *corresponding day* (2028-06-01) rather
  than the day before it (**2028-05-31**). Under 民法 143 a period in months ends on the day
  before the corresponding day, and the period starts the day after the year end (初日不算入).
  **The first control re-derived the same wrong rule and reported 0 mismatches over 24 cases.**
  Replaced with 6 hand-computed cases including two year boundaries and a leap February.
  *A control that shares its formula with the instrument measures nothing.*
* **`155-D3`** — `validate.py` applied the 区分 obligation item-wide and so failed its own
  conformant output on 8 leaves. Counting the clause in the XML showed 区分 is attached to
  individual sub-items (19 of 42). Now per-leaf, with `N4`/`N4b` as a matched pair: flattening
  sub-item 9 must fail, flattening sub-item 12 must pass.
* **`155-D4`** — the licence probe tried `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` and
  `LICENCE` but **not `LICENCE.txt`**, and so reported the European Commission's own repository
  as unlicensed. The file is `LICENCE.txt`, British spelling, 15,170 B, **GNU GPL v2**. GitHub's
  own API classifies it correctly, so this was a defect in *this* probe, not in the KB's figure —
  but any third-party scanner probing only the American spelling inherits it.

## Licence note on the reference design

`digital-services-act/transparency-database` carries **three licence signals that disagree**:

| signal | says |
|---|---|
| `LICENCE.txt` (root, 15,170 B, read) | **GPL-2.0** — the actual grant |
| `composer.json` | `{"name":"laravel/laravel","license":"MIT"}` — the unmodified Laravel skeleton |
| `resources/markdown/data-license.md` | **CC BY 4.0** for the **data** (Commission Decision 2011/833/EU) |

**The software is GPL-2.0 and the data is CC BY 4.0.** That distinction is commercially
load-bearing: the schema is expressed in the data, so it can be studied and reimplemented
under CC BY 4.0 attribution without touching the GPL-2.0 code.

## The gap this measures

`dsa_gap.py`: **13 of 42** Article 28 leaves (30 %) have any counterpart column in the
Commission's 38-column `statements_beta` schema. **Three of seven items have zero.** The
cardinalities differ — one row per moderation *decision* against one *document* per provider
per year. **The Commission's database is a reference for infrastructure, not for schema.**
