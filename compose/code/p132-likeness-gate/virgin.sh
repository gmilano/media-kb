#!/usr/bin/env bash
# virgin_v10 — pass 132. Inherited from p131; adds TERM 5 (possessive/plural-s
# boundary) per the standing instruction "assume a seventh term exists".
# Four inherited terms per token:
#   T1 bare substring
#   T2 hyphen-insensitive (hyphen/space/underscore interchangeable)
#   T3 word-bounded (\b...\b, case-insensitive)
#   T4 split of T3 into HEADING lines (^#{1,6} ) vs CONTENT lines
# T5 (new): word-bounded allowing a trailing 's or s, to catch "likeness's",
#   "publicists" that T3's right boundary already permits but that a
#   multi-word token ("press kit" -> "press kits") silently drops.
set -u
FILES=$(find agents repos verticals intel compose -name '*.md' -type f | sort)
probe () {
  local tok="$1"
  local flex; flex=$(printf '%s' "$tok" | sed 's/[- _]/[- _]/g')
  local bnd="\\b${flex}\\b"
  local plr="\\b${flex}(s|'s|es)?\\b"
  local t1 t2 t3h t3c t5
  t1=$(grep -icE -- "$(printf '%s' "$tok" | sed 's/[][\.*^$]/\\&/g')" $FILES 2>/dev/null | awk -F: '{s+=$2} END{print s+0}')
  t2=$(grep -icE -- "$flex"  $FILES 2>/dev/null | awk -F: '{s+=$2} END{print s+0}')
  t3h=$(grep -hiE -- "$bnd" $FILES 2>/dev/null | grep -cE '^#{1,6} ')
  t3c=$(grep -hiE -- "$bnd" $FILES 2>/dev/null | grep -cvE '^#{1,6} ')
  t5=$(grep -hicE -- "$plr" $FILES 2>/dev/null | awk '{s+=$1} END{print s+0}')
  printf '| `%s` | %s | %s | %s | %s | %s |\n' "$tok" "$t1" "$t2" "$t3h" "$t3c" "$t5"
}
echo "| token | T1 bare | T2 hyphen-insens | T3 headings | T3 content | T5 plural/poss |"
echo "|---|---|---|---|---|---|"
for t in "$@"; do probe "$t"; done
