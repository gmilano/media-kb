#!/usr/bin/env bash
# pass 174 — fetch ONLY the screened licence files. 171-R1: curl only against raw.
# 173-R3: the correct reader is the UNION of HEAD-resolution and the three guesses, never
# HEAD alone (net -3 when HEAD replaces the guesses).
set -u
out="$(cd "$(dirname "$0")" && pwd)/bodies"
mkdir -p "$out"
while IFS=$'\t' read -r fam slug spelling nbytes; do
  [ -z "${slug:-}" ] && continue
  safe=$(echo "$slug" | tr '/' '_')
  dst="$out/$safe"
  [ -s "$dst" ] && continue
  head=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
  for br in $head main master develop; do
    [ -z "$br" ] && continue
    code=$(curl -s -o "$dst.tmp" -w '%{http_code}' \
      "https://raw.githubusercontent.com/$slug/$br/$spelling" 2>/dev/null)
    if [ "$code" = "200" ] && [ -s "$dst.tmp" ]; then
      mv "$dst.tmp" "$dst"; echo -e "$fam\t$slug\t$spelling\t$nbytes\t$br\t$(wc -c < "$dst")"; break
    fi
    rm -f "$dst.tmp"
  done
  [ -s "$dst" ] || echo -e "$fam\t$slug\t$spelling\t$nbytes\tNONE\t0"
done < screen.tsv
