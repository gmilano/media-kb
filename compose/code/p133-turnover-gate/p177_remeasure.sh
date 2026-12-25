#!/usr/bin/env bash
# 133-P1: re-run Pattern 177 (pass 68) verbatim queries, 65 passes later.
q () {
  local query="$1"
  local n
  n=$(gh api -X GET search/repositories -f q="$query" -f per_page=1 --jq '.total_count' 2>/dev/null)
  printf "%-40s total_count=%s\n" "\"$query\"" "${n:-ERR}"
  sleep 2
}
echo "=== Pattern 177 verbatim queries (pass 68 values in brackets) ==="
q "change list conform editorial"      # [0]
q "conform automation broadcast"       # [0]
q "relink media editorial"             # [0]
q "EDL conform"                        # [5]
echo
echo "=== negative control, GENERATED from /dev/urandom (133-P10) ==="
q "fgflgxjgbjwmb"
