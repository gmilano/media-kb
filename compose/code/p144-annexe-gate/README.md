# p144-annexe-gate — the Annex E census and licence gate

Shelf debt 1 of pass 144: recover the **seven key names** that GB 45438-2025 Annex E fixes for the
`AIGC` metadata field, and verify every repository the recovery touches.

## What ran

| File | What it does |
|---|---|
| `census_repos.txt` | the 15 repositories surfaced by `search/code` for `GB 45438` / `AIGC` / `标识` |
| `verify_repos.sh` | existence via `git ls-remote`, stars/push via `search/repositories` with a `repo:` qualifier. 🔴 **`repos/{owner}/{repo}` is NOT used** — it is scoped to the session's attached repositories and returns 403 otherwise (`143-R1`) |
| `verified.tsv` | its output: **15 of 15 exist, 0 gone** |
| `fetch_licence.sh` | 22 spellings × 2 branches, British `LICENCE` included (`Pattern 412` step 1) |
| `licence_fetch.tsv` | 11 found, **4 absent in every spelling** |
| `licence_law8.py` | classification by **grant verb**, whitespace collapsed before matching, `UNCLASSIFIED` rather than a guess (`Pattern 412` steps 2–4) |
| `licence_law8.tsv` | its output |
| `corpus/` | every licence file read, kept so the verdicts can be re-derived |

## 🔴 The defect this instrument shipped with, preserved deliberately

`fetch_licence.sh` **breaks out of its spelling loop on the first HTTP 200**. That makes a
**dual-licensed** repository report as whichever filename the probe reaches first — which is how
`storytold/artcraft` (44,294★) was published as "MIT" for two passes when it is **MIT *or*
Apache-2.0 at the licensee's option**. The script is **not fixed here**: it is the evidence that the
API-badge/byte-read disagreement was a real signal rather than noise. **`Pattern 414` is the fix** —
collect every matching filename, never the first.

`corpus/storytold_artcraft__LICENSE-APACHE.txt` was fetched by hand afterwards and is kept beside the
`__LICENCE.txt` the loop stopped on, so both halves of that grant are on disk.
