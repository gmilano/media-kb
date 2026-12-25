#!/usr/bin/env bash
# p146 — rider probe. `145-R2`: a grant verb is NECESSARY, NOT SUFFICIENT.
# A permissive licence file that is LARGER than its canonical length carries something extra.
# Canonical: Apache-2.0 = 11,357 B (+/- line-ending drift); MIT = 1,057 B + len(holder).
# Usage: rider_probe.sh <repos.txt>
set -u
SPELLINGS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENSE-MIT LICENSE-APACHE COPYING"
BRANCHES="main master"
printf "%-46s %-11s %9s %-7s %s\n" "REPO" "VERB" "BYTES" "RIDER?" "MARKERS"
while read -r repo; do
  [ -z "$repo" ] && continue
  found=""; bytes=0; body=""
  for br in $BRANCHES; do
    for sp in $SPELLINGS; do
      b=$(curl -s --max-time 12 "https://raw.githubusercontent.com/$repo/$br/$sp" 2>/dev/null)
      [ -z "$b" ] && continue
      case "$b" in '404: Not Found'*) continue;; esac
      found="$sp"; body="$b"; bytes=$(printf '%s' "$b" | wc -c); break 2
    done
  done
  if [ -z "$found" ]; then printf "%-46s %-11s %9s %-7s %s\n" "$repo" "NO-FILE" "-" "-" "-"; continue; fi
  flat=$(printf '%s' "$body" | tr -s '[:space:]' ' ')
  verb="OTHER"
  case "$flat" in
    *"Apache License"*"Version 2.0"*) verb="Apache-2.0";;
    *"to deal in the Software without restriction"*) verb="MIT";;
    *"GNU AFFERO"*) verb="AGPL";;
    *"GNU GENERAL PUBLIC"*) verb="GPL";;
    *"Redistribution and use in source and binary"*) verb="BSD";;
  esac
  # expected canonical size for the detected verb
  rider="no"; markers=""
  case "$verb" in
    Apache-2.0) [ "$bytes" -gt 11600 ] && rider="YES";;
    MIT)        [ "$bytes" -gt 1200 ]  && rider="YES";;
  esac
  for m in "Additional Terms" "additional conditions" "multi-tenant" "multitenant" "as a service" "SaaS" "commercial license" "Commercial License" "may not use" "logo or trademark" "LOGO"; do
    case "$flat" in *"$m"*) markers="$markers,$m";; esac
  done
  [ -n "$markers" ] && [ "$verb" != "OTHER" ] && [ "$verb" != "AGPL" ] && [ "$verb" != "GPL" ] && rider="YES"
  printf "%-46s %-11s %9s %-7s %s\n" "$repo" "$verb" "$bytes" "$rider" "${markers#,}"
done < "$1"
