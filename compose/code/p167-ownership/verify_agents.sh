#!/bin/bash
# 165-R1: family decided by the EARLIEST TITLE in the TEXT, never by a pattern-list order
# and never by a MENTION (a canonical GPL-3.0 names "Affero" 3x and "Lesser" once).
# 164-R6: bytes from the saved FILE. 165-R3: raw PATH segment is case-sensitive.
slug="$1"; out="$2"; safe="${slug//\//__}"
for L in LICENSE LICENSE.md LICENSE.txt LICENCE COPYING LICENSE-MIT LICENSE-APACHE; do
  f="$out/$safe::$L"
  code=$(curl -s -o "$f" -w '%{http_code}' --max-time 25 "https://raw.githubusercontent.com/$slug/HEAD/$L")
  if [ "$code" = "200" ]; then
    sz=$(stat -c%s "$f")
    title=$(grep -m1 -v '^[[:space:]]*$' "$f" | tr -d '\r' | sed 's/^[[:space:]]*//' | cut -c1-70)
    # AGPL-only clause, the correct discriminant (164-R3)
    rni=$(tr -s '[:space:]' ' ' < "$f" | grep -oic 'remote network interaction')
    printf '%s\t%s\t%s\t%s\trni=%s\n' "$slug" "$L" "$sz" "$title" "$rni"
  else rm -f "$f"; fi
done
