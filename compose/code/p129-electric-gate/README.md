# p129-electric-gate

Pass 129's existence gate. **Reused from `p128-existence-gate/verify_repos.sh` unmodified** — which is the
point: the gate is now infrastructure, not a per-pass artefact.

- `census_repos.txt` — the 16 repos of the pass-129 census. Result: **16/16 EXISTS**, controls discriminating.
- `cited_repos.txt`  — the 21 further repos named anywhere in pass 129's prose. Result: **21/21 EXISTS**.

Both runs exited 0 with `negative=ABSENT positive=EXISTS`. **`curl -sI` is NOT used**: in this environment
it returns HTTP 403 for every github.com URL, and a uniform batch cannot distinguish "all absent" from
"instrument broken" (`127-R8`).

## Licence-byte measurement — read this before reusing the method

Pass 129 found two defects in its own byte counting (`129-R6`):

1. `bytes=$(curl -s "$url" | wc -c)` **undercounts by 1–3 B** — command substitution strips trailing
   newlines. Use `curl -o file` then `wc -c < file`.
2. `curl -s -o file "$url"` without `-f` **writes the 404 body into the file**, producing a plausible
   14-byte "licence". Always pass `-f`, or check the HTTP code.

Correct form:

    curl -sfL --max-time 25 -o "$out" "https://raw.githubusercontent.com/$repo/$branch/$name" \
      && bytes=$(wc -c < "$out")
