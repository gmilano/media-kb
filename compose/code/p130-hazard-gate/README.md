# p130-hazard-gate

Pass 130's existence gate. **`verify_repos.sh` reused from `p128-existence-gate/` UNMODIFIED** for the
third consecutive pass — the gate is infrastructure, not a per-pass artefact.

- `census_repos.txt` — the 22 repos of the pass-130 census. Result: **22/22 EXISTS**, controls discriminating.
- `cited_repos.txt`  — the 17 further repos named anywhere in pass 130's prose. Result: **16/17 EXISTS,
  1 ABSENT**, controls discriminating.

🥇🥇🥇 **The cited run earned its keep this pass.** `sherbalex/Safety-and-Stunts` was returned live by
`gh api search/repositories -f q='stunt safety'` — it was one of the four members of a probe this KB has
published twice — and `git ls-remote` says it does not exist. **It had already been written into
`agents/trending.md` as a finding and was corrected out of it by this gate before publication.**

## Channel map measured this pass (`130-R5`)

| Channel | Scope | Use it for |
|---|---|---|
| `gh api search/*` | **All of GitHub** | Metadata: stars, `license.spdx_id`, description, totals |
| `gh api repos/{o}/{r}`, `users/{l}` | **Attached repos only** (HTTP 403 otherwise) | Nothing, across this KB's census |
| `raw.githubusercontent.com` | **All public repos** | File CONTENT — the byte-read licence method |
| `git ls-remote` | **All public repos** | **EXISTENCE — the only channel that answers it** |

`curl -sI` remains unusable as an existence verifier (HTTP 403 for every github.com URL, **16th
consecutive pass**). `search/repositories` is **not** an existence oracle in either direction: it denied
`HITsz-TMG/FilmAgent`, which exists, and served `sherbalex/Safety-and-Stunts`, which does not.

## Licence-byte measurement

Unchanged from `p129-electric-gate/README.md`, and both of pass 129's defects were avoided:

    curl -sfL --max-time 25 -o "$out" "https://raw.githubusercontent.com/$repo/$branch/$name" \
      && bytes=$(wc -c < "$out")

Never `$(curl …)` (strips trailing newlines, −1 to −3 B); never `-o` without `-f` (writes the 404 body as
a plausible 14-byte "licence"). **Pass 130's corrected MIT formula depends on a ±1 B reading, so this is
not a hygiene point — it is the measurement.**
