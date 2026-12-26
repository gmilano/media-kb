# p159-leafmap — the 85 workbooks, and the EU↔Japan leaf map

Nomination 1 for pass 159 asked for two things: the emptiness ranking across all 85 EU
harmonised filers, and the crosswalk from the EU's 11 sections onto Japan's 42 Article 28
leaves. Both were produced. **Both contradict the pass that nominated them.**

## Files

| file | what it is |
|---|---|
| `census_sections.py` | **v1, kept unchanged as a control arm. It is wrong.** Section-level, English-only, `rows[0]` as header |
| `census_sections_v2.py` | **v2, kept unchanged as a control arm. Also wrong.** Multilingual + applicability-gated, but scores every section by a `Value` column |
| `census_sections_v3.py` | **the oracle.** Shape-aware (LONG vs WIDE), applicability-gated, multilingual, header-row-seeking |
| `class_breakdown.py` | population per applicability class, so no rate is quoted on the wrong denominator. Imports v3 rather than re-implementing it |
| `zero_vs_blank.py` | the NULL/ZERO question — is a blank cell a zero? Measured per filer |
| `crosswalk.py` | the 11 EU sections against the 42 Japanese leaves. Asserts every leaf key against `../p155-article28/schema_art28.py` |
| `crosswalk.json` | generated, the map as data |
| `taiwan_join.py` | `159-P4` — tests the three candidate join keys between Taiwan's Art. 42 registry and the platforms' own filings for **value overlap**, not for column presence |
| `census_unordered.sh` | the census run UNORDERED and stars-ordered at the same `per_page`, so the difference is attributable to ordering alone |
| `probes.sh` | channel probes, each a CONTROLLED pair — a real target and an invented one |
| `section_census*.json` | generated per-cell verdicts for v1 / v2 / v3 |

## Run

```sh
git clone --filter=blob:none --no-checkout --depth 1 https://github.com/krmayn/dsa-transparency-data corpus
cd corpus && git sparse-checkout init --cone && git sparse-checkout set harmonised-reports
git checkout HEAD -- harmonised-reports            # 57 MB, 935 CSVs
git cat-file -p HEAD:vlop-dsa.json > ../vlop-dsa.json

python3 -I census_sections_v3.py <extracted-dir> <vlop-dsa.json> --json section_census_v3.json
python3 -I class_breakdown.py    <extracted-dir>
python3 -I zero_vs_blank.py      <extracted-dir>
python3 -I crosswalk.py
python3 -I taiwan_join.py ../../../taiwan-anti-fraud.json   # or the corpus copy
./census_unordered.sh ; ./probes.sh
```

`gh api repos/.../contents` is refused for both repositories (8th reproduction of `148-R4`);
`git ls-remote` + `git clone` + `git cat-file` are the whole retrieval channel.

## The five defects, all localisation, all inflating POPULATED

My own oracle broke five times this pass, and **three of the five landed in the oracle rather
than in the code under test**. They are listed here because v1 and v2 are kept runnable:

| id | defect | effect |
|---|---|---|
| D1 | `rows[0]` taken as the header | `konami` ships `PRIVATE & CONFIDENTIAL` as row 1, `veepee` ships `NMDA` + a blank row. 2 of 85 misparsed |
| D2 | a column literally named `value` | 15 of 85 filers localise the header (`Valeur`, `Wert`, `Wartość`, snake_case). v1 fell back to "join every cell", which is non-empty for any row carrying a localised Applicability label |
| D3 | an English-only placeholder token | the template's blank-period marker is localised: `YYYY-MM-DD` / `JJJJ-MM-TT` / `AAAA-MM-JJ` / `RRRR-MM-DD` |
| D4 | an English-only nullish set | Polish `nd` (*nie dotyczy*) scored as a supplied figure |
| D5 | **one schema assumed where there are two** | sections 02–06 have **no `Value` column at all**. v2 reported them 100 % blank across all 85 filers — contradicted by one `head -2` |

**Net effect of D1–D4:** v1 reported **11** filers populating section 09. The answer is **3**.
**Net effect of D5:** v2 would have published "every filer leaves 100 % of its notices and
member-state-orders tables blank" while Reddit's own file reports 13,630 notices and 683,625
own-initiative terms-and-conditions measures.

## The one-line result

*The EU's "11-section machine-readable template" is two schemas; its emptiest sections are the
two it marks inapplicable; a blank in it is not a zero; and 33 of Japan's 42 leaves map onto it.*
