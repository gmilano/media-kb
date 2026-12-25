# p131-continuity-gate

Pass 131's existence gate. **`verify_repos.sh` reused from `p128-existence-gate/` UNMODIFIED for the
fourth consecutive pass** — `diff` against `p130-hazard-gate/verify_repos.sh` is empty. The gate is
infrastructure, not a per-pass artefact.

- `census_repos.txt` — the 24 repos of the pass-131 census. Result: **24/24 EXISTS**, controls
  discriminating.
- `cited_repos.txt` — the 14 further repos named anywhere in pass 131's prose (mirrors, captors,
  inherited rows). Result: **14/14 EXISTS**, controls discriminating.
- **Negative re-check:** `sherbalex/Safety-and-Stunts`, the repository the search index served to pass 130
  and which does not exist, was re-probed and is **still ABSENT**. Pass 130's correction reproduces.

## `licence_bytes.sh` — new this pass, and it is the measurement, not hygiene

Reads a repo's licence file by bytes across **22 spellings × 2 branches** (`raw.githubusercontent.com` is
case-sensitive — healthcare's `48-L3`), prints the byte count, whether the file ends in a newline, and the
copyright line. Constraints inherited from p129/p130 and **not** to be relaxed:

    curl -sfL --max-time 25 -o "$out" "https://raw.githubusercontent.com/$repo/$branch/$name"
    bytes=$(wc -c < "$out")

Never `$(curl …)` (strips trailing newlines); never `-o` without `-f` (writes a 404 body as a plausible
tiny "licence").

### The law this pass closed, 16/16

> **`licence_bytes = template_base + bytelen(copyright line) + 1·[file opens with a blank line] + bytelen(terminator after the last line)`**
>
> **MIT `template_base` = 1,037 B** — 13/13 exact · **Apache-2.0 `template_base` = 11,311 B** — 3/3 exact

Three results that retire the old practice:

1. **`Netflix/ttal-dapt-conv` and `Ikteder/ShotContinuity-2B` are both 11,343 B with different holders**
   (`Copyright 2015 Netflix, Inc.` / `Copyright 2026 Alibaba Cloud`, both 31 bytes). **Byte equality is
   not an identity test.**
2. **`kabirahuja2431/FlawedFictions` ends in a SPACE, not a newline** — same byte count as a file that
   ends in a newline. Pass 130's `−1·[no trailing newline]` is a special case of a terminator's length.
3. **`billpar/ai-cinematic-pipeline` has an EMPTY holder** and is **1,056 B** — one byte under the
   "baseline". **There is no floor; there is a template and a name.**

## Channel map, unchanged from `130-R5` and re-measured here

| Channel | Scope | Use it for |
|---|---|---|
| `gh api search/*` | All of GitHub | Metadata only. **No phrase operator** (pass 124): every quoted probe is an AND of terms |
| `raw.githubusercontent.com` | All public repos | File CONTENT — licences **and primary legal text** |
| `git ls-remote` | All public repos | **EXISTENCE — the only channel that answers it** |
| `curl -sI` | — | 🔴 Unusable, HTTP 403 for everything, **17th consecutive pass** |
| `WebFetch` | Allow-listed hosts only | Works; `planalto.gov.br` and `iatselocal634.com` fail **DNS resolution** |
