# p134 — the dub-stage gate (sound-post turnover)

Instruments for pass 134 (2026-12-25). **Everything here RAN; nothing is a catalogued claim.**

## `licence_law2.py` — the repaired licence law

Supersedes `../p133-turnover-gate/licence_law.py`. Pass 133's MIT base of **1,026** folded the copyright
line's own newline into the base, which is algebraically identical for ONE copyright line and silently
wrong for two.

    MIT_bytes = 1025 + len(title) + Σᵢ (len(copyright_lineᵢ) + 1) + len(trailing whitespace)

Two breaks closed it, both measured, neither excused:

| File | Actual | Pass-133 law | Miss | Cause |
|---|---|---|---|---|
| `jms5194/MarkerMatic` | 1,113 B | 1,075 | **+38** | a SECOND copyright line (37 B + newline) |
| `pyroqbit/ardour-mcp` | 1,069 B | 1,068 | **+1** | trailing SPACE, no terminating newline |

**Validation:**

    python3 -I licence_law2.py corpus/mit_*.txt                    # 8/8 EXACT (this pass)
    python3 -I licence_law2.py ../p133-turnover-gate/corpus/*.txt  # 10/10 EXACT (regression)

**18/18 across both corpora; 15/15 counting MIT files alone.** The two files named above are kept in
`corpus/` with their defect in the filename so the regression cannot silently lose them.

🔴 **The Apache limb does NOT close** (`134-G1`). `apache_soundcraft_NO-APPENDIX.txt` is 10,174 B with the
appendix stripped **but the patent grant (§3) intact** — benign, the Rust dual-licence convention.
`apache_open-dubbing_MINUS32.txt` is 11,325 B with the appendix **present** and the placeholder
**unfilled**, i.e. **32 bytes short of the base with no identified cause**. Stated as unexplained.

## `verify_repos.sh` — existence, the only way this KB accepts it

    ./verify_repos.sh census_repos.txt

Uses `git ls-remote --exit-code`. 🔴 **`curl -sI` is NOT a verifier and this pass proved why with a
matched pair**: it returns **403 for a real repository AND for a nonexistent one**, and its FIRST line is
the proxy's `HTTP/1.1 200 Connection Established` for both. **`curl -sI URL | head -1` reports `200 OK`
for a repository that does not exist.** 15th consecutive pass.

## `fetch_licence.sh` — the channel that works (`134-R4`)

    ./fetch_licence.sh OUTDIR owner/repo [owner/repo ...]

`gh api repos/{owner}/{repo}/contents/LICENSE` is **session-scoped** and returns HTTP 403 for repositories
this session has not attached — which reads as a MISSING FILE. This pass got **ABSENT on 12 of 12**
sound-post repositories that way, and **all twelve readings were false**; the positive control
(`markreidvfx/pyaaf2`, catalogued at 1,076 B) returned ABSENT in the same batch and exposed it.
**`git clone --depth 1` reaches any public repository.** `search/repositories`, which takes no repository
argument, is also unaffected.

📌 **Rule this encodes: an absence is evidence only when a presence was proven through the SAME channel in
the SAME batch.**

## `shelf.sh` — the nine-term shelf probe

    ./shelf.sh "re-recording mixer" "dub stage" ...

Prints headings and content-line counts per token over `agents repos verticals intel compose`, excluding
`predictions_*_scored.md` from the content denominator (`132-G0b`). **The ninth term (cardinality) is a
THRESHOLD, not a count** — see `compose/predictions_pass134.md` for the table it is read against.
