#!/usr/bin/env bash
# pass 175 -- fetch ONE licence body. 171-R1: curl only against raw.githubusercontent.com.
# 173-R3: the reader is the UNION of HEAD-resolution and the three guesses, never HEAD alone.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"; out="$HERE/bodies"; mkdir -p "$out"
IFS=$'\t' read -r fam slug spelling nbytes <<< "$1"
[ -z "${slug:-}" ] && exit 0
safe=$(echo "$slug" | tr '/' '_'); dst="$out/$safe"
if [ -s "$dst" ]; then printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$fam" "$slug" "$spelling" "$nbytes" CACHED "$(wc -c < "$dst")"; exit 0; fi
head=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
for br in $head main master develop; do
  [ -z "$br" ] && continue
  code=$(curl -s -o "$dst.tmp" -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$spelling" 2>/dev/null)
  if [ "$code" = "200" ] && [ -s "$dst.tmp" ]; then
    mv "$dst.tmp" "$dst"
    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$fam" "$slug" "$spelling" "$nbytes" "$br" "$(wc -c < "$dst")"; exit 0
  fi
  rm -f "$dst.tmp"
done
printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$fam" "$slug" "$spelling" "$nbytes" NONE 0
