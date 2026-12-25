#!/bin/bash
# Shelf probe for media-kb. Term counts: headings vs content lines.
# Usage: shelf.sh "token" ...
cd /tmp/media-kb || exit 1
GLOBS="agents repos verticals intel compose"
printf "%-34s %8s %9s\n" "TOKEN" "HEADINGS" "CONTENT"
for tok in "$@"; do
  # hyphen/space insensitive, word-bounded, case-insensitive, allow plural/possessive
  pat=$(printf '%s' "$tok" | sed 's/[ _-]/[ _-]/g')
  h=$(grep -rhiE "^#{1,6} .*\b${pat}(s|es|'s)?\b" --include='*.md' $GLOBS 2>/dev/null | wc -l)
  c=$(grep -rhiE "\b${pat}(s|es|'s)?\b" --include='*.md' $GLOBS 2>/dev/null \
      --exclude='predictions_*_scored.md' | wc -l)
  printf "%-34s %8s %9s\n" "$tok" "$h" "$c"
done
