#!/usr/bin/env bash
# pass 175, nomination 3 -- the FAMILY-NAMED-EXTENSION reader over the 285 withheld NEEDS-TEXT repos.
# 174-R5: `LICENSE.GPL`/`LICENSE.MPL` at the ROOT -- the extension names the FAMILY, not the format.
# The spelling list is IRREDUCIBLY A GUESS: `gh api repos/<slug>/contents` is 403 per-repository SCOPE
# in this session (probed before the seal), so no channel enumerates root files. That limit is the
# finding, not a workaround.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"; out="$HERE/fam_bodies"; mkdir -p "$out"
SPELLINGS="LICENSE.GPL LICENSE.MPL LICENSE.APACHE LICENSE.BSD LICENSE.LGPL LICENSE.AGPL LICENSE.MIT"
IFS=$'\t' read -r slug spelling nbytes title <<< "$1"
[ -z "${slug:-}" ] && exit 0
head=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
[ -z "$head" ] && head=main
for sp in $SPELLINGS; do
  safe="$(echo "$slug" | tr '/' '_').$sp"
  code=$(curl -s -o "$out/$safe.tmp" -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$head/$sp" 2>/dev/null)
  if [ "$code" = "200" ] && [ -s "$out/$safe.tmp" ]; then
    mv "$out/$safe.tmp" "$out/$safe"
    printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$head" "$sp" "$code" "$(wc -c < "$out/$safe")"
  else
    rm -f "$out/$safe.tmp"
    printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$head" "$sp" "$code" 0
  fi
done
