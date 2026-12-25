#!/bin/bash
# Fetch LICENSE bytes via CLONE, not via the contents API (134-R4).
# ALWAYS include a known-good positive control in the same batch.
out="$1"; shift; mkdir -p "$out"
for repo in "$@"; do
  d="$out/$(echo "$repo" | tr '/' '_')"
  rm -rf "$d"
  if timeout 240 git clone -q --depth 1 --filter=blob:none "https://github.com/$repo" "$d" 2>/dev/null; then
    f=$(find "$d" -maxdepth 1 -iname 'licen*' -o -maxdepth 1 -iname 'copying*' | head -1)
    if [ -n "$f" ]; then printf "%-46s %-16s %6s B\n" "$repo" "$(basename "$f")" "$(wc -c < "$f")"
    else printf "%-46s %s\n" "$repo" "NO-LICENCE-FILE"; fi
  else printf "%-46s %s\n" "$repo" "CLONE-FAILED"; fi
done
