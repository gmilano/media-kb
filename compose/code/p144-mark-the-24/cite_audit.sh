#!/usr/bin/env bash
# 144-P6: is any licence-absent repo cited by a Pattern as a BUILD-ON recommendation?
set -u
cd "$(dirname "$0")/../../.."
printf 'repo\tpatterns_md_hits\tpattern_ids\tother_content_files\n'
while read -r r; do
  n=$(grep -c -F "$r" compose/patterns.md 2>/dev/null); n=${n:-0}
  ids=""
  if [ "$n" -gt 0 ]; then
    ids=$(awk -v repo="$r" '
      /^## Pattern [0-9]+/ { split($0,a," "); cur=a[3] }
      index($0, repo) > 0 && cur != "" { print cur }
    ' compose/patterns.md | sort -un | tr '\n' ',' | sed 's/,$//')
  fi
  others=$(grep -l -F "$r" agents/top.md repos/foundations.md verticals/solutions.md intel/market.md intel/trends.md 2>/dev/null | tr '\n' ' ')
  printf '%s\t%s\t%s\t%s\n' "$r" "$n" "${ids:--}" "${others:--}"
done < compose/code/p144-mark-the-24/the24.txt
