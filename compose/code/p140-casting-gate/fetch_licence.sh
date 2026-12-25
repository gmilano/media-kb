#!/usr/bin/env bash
# Pass 140 — fetch licence files by RAW GET with a positive control.
# 🔴 `curl -sI` (HEAD) is 403 through this session's proxy for the 21st consecutive
# pass. Pass 140's correction: HEAD is refused, GET is NOT. Every probe below is a
# GET to a raw path, and every repository carries a README control — an absence is
# only recorded as an absence when the control returns 200 (`134`'s rule).
set -u
OUT="$(dirname "$0")/corpus"; mkdir -p "$OUT"
while read -r repo tag; do
  [ -z "${repo:-}" ] && continue
  ctl=0
  for b in main master; do
    c=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$repo/$b/README.md")
    [ "$c" = "200" ] && ctl=1 && break
  done
  found=""
  for f in LICENSE LICENSE.md LICENSE.txt LICENCE LICENSE.rst COPYING COPYING.txt license license.md license.txt LICENSE-MIT LICENSE-APACHE; do
    for b in main master; do
      t=$(mktemp)
      c=$(curl -s -o "$t" -w '%{http_code}' "https://raw.githubusercontent.com/$repo/$b/$f")
      if [ "$c" = "200" ]; then
        cp "$t" "$OUT/$(echo "$repo" | tr '/' '_')__${f}.txt"; found="$found $f@$b"
      fi
      rm -f "$t"
    done
  done
  printf '%-48s control=%s licence=%s\n' "$repo" "$ctl" "${found:-NONE-FOUND}"
done < "$(dirname "$0")/census_repos.txt"
