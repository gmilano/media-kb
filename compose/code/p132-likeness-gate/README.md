# `p132-likeness-gate` — pass 132 instruments (unit stills, publicity & the EPK)

| Script | Inherited from | Status this pass |
|---|---|---|
| `verify_repos.sh` | `p128-existence-gate`, via `p129`/`p130`/`p131` | ✅ **REUSED UNMODIFIED, 5th consecutive pass** (`diff` vs `p131-continuity-gate/` empty). Census **30/30 EXISTS**, cited **21/21 EXISTS**, controls discriminated on both runs |
| `virgin.sh` | `virgin_v9` (p131) | 🔧 **`virgin_v10`** — adds **T5**, the plural/possessive boundary, so a multi-word token (`press kit` → `press kits`) is not silently dropped |
| `licence_bytes.sh` | `p131-continuity-gate` | 🔧 **Corrected THREE times** — see below |
| `front_v1.sh` | **NEW** — replaces `Pattern 169` / `badge_v1` for the repo-side case | 🆕 1 flag in 20, 33× separation |

## `licence_bytes.sh` — three corrections, each from a defect this pass made

1. **THE TERM.** Pass 131's `template_base + bytelen(copyright line)` is ambiguous about the line's own
   LF. Restated explicitly: **`MIT = 1,037 + bytelen(copyright line, no LF) + 1`** → **exact on 5/5**.
   🔴 Pass 131's reading scores all five clean files as +1 errors and `exifr` as the only hit — an
   inversion.
2. **THE FETCH.** `curl` without `-f` writes the 404 **body** (`404: Not Found`, 14 B) and `test -s`
   accepts it. **The first run of this script's successor manufactured four phantom licences that way.**
   Gate on `%{http_code}`.
3. **THE MATCH.** `/^[[:space:]]*Copyright/i` matches Apache-2.0's **body prose**
   (*"copyright notice that is included in or attached to the work"*). Require a year or `(c)`.

Whitespace is normalised with `tr -s '[:space:]' ' '` **before** matching the MIT grant verb, because the
GitHub template breaks `to deal in the Software without restriction` at column 76 (healthcare `3052-R4`).

## `front_v1.sh` — why `badge_v1` was replaced rather than extended

`badge_v1` greps a README for installer vocabulary. On `ClientBlue553/camera-bits-photo-mechanic`
(374★ in 12 days, impersonating proprietary Photo Mechanic) it returns **zero**: every one of those words
now lives on the front's GitHub Pages site, and the repository holds a clean requirements table and a
"Recipes" section.

```
flag ⇔ stars >= 50 AND forks + open_issues == 0 AND stars/day >= 5
```

**1 flag in 20 censused repositories. 31.17★/day against ≤0.95★/day for every genuine repo.**
⚠️ Zero engagement **alone** is not the signature — `NextWeb4/photo-metadata-editor` has zero engagement
and is clean, because it took 165 days. 🔴 **Never fetch the payload.**

## Not citable

No tool here was deployed or run against a production system. Everything is measured from
`search/repositories`, `search/code`, `raw.githubusercontent.com` and `git ls-remote`.
🔴 **`gh api repos/{owner}/{repo}` is HTTP 403 for every repository outside this session's authorised
set**, and **all six official hosts probed this pass were rejected at the network layer**.
