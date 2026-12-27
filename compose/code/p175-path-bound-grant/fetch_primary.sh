#!/usr/bin/env bash
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"; out="$HERE/nt_bodies"; mkdir -p "$out"
IFS=$'\t' read -r slug spelling nbytes <<< "$1"
[ -z "${slug:-}" ] && exit 0
safe=$(echo "$slug" | tr '/' '_'); dst="$out/$safe"
head=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
for br in $head main master develop; do
  [ -z "$br" ] && continue
  code=$(curl -s -o "$dst.tmp" -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$spelling" 2>/dev/null)
  if [ "$code" = "200" ] && [ -s "$dst.tmp" ]; then
    mv "$dst.tmp" "$dst"; printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$spelling" "$nbytes" "$br" "$(wc -c < "$dst")"; exit 0
  fi
  rm -f "$dst.tmp"; [ "$code" = "429" ] && sleep 1
done
printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$spelling" "$nbytes" "FAIL:$code" 0
