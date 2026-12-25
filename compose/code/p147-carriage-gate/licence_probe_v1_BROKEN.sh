#!/usr/bin/env bash
# p147 licence prober. Collects EVERY spelling (Pattern 414), BOTH branches,
# classifies by GRANT VERB with whitespace normalised first (healthcare 3052-R4),
# and screens for a RIDER above the permissive text (145-R2).
SPELLINGS="LICENSE LICENSE.txt LICENSE.md LICENCE LICENCE.txt LICENCE.md license license.txt license.md licence licence.txt licence.md LICENSE-MIT LICENSE-APACHE LICENSE-APACHE-2.0 COPYING COPYING.txt copying COPYRIGHT NOTICE LICENSE.rst LICENSE-2.0.txt"
for repo in "$@"; do
  found=0
  for br in main master; do
    for sp in $SPELLINGS; do
      url="https://raw.githubusercontent.com/$repo/$br/$sp"
      body=$(curl -s --max-time 20 -w '\n%{http_code}' "$url" 2>/dev/null)
      code=$(printf '%s' "$body" | tail -1)
      [ "$code" != "200" ] && continue
      text=$(printf '%s' "$body" | sed '$d')
      bytes=$(printf '%s' "$text" | wc -c | tr -d ' ')
      flat=$(printf '%s' "$text" | tr -s '[:space:]' ' ')
      fam="UNKNOWN"
      case "$flat" in
        *"to deal in the Software without restriction"*) fam="MIT(verb)";;
        *"Licensed under the Apache License"*|*"Apache License"*"Version 2.0"*) fam="Apache-2.0(verb)";;
        *"Redistribution and use in source and binary forms"*) fam="BSD(verb)";;
        *"GNU LESSER GENERAL PUBLIC LICENSE"*) fam="LGPL";;
        *"GNU AFFERO GENERAL PUBLIC LICENSE"*) fam="AGPL";;
        *"GNU GENERAL PUBLIC LICENSE"*) fam="GPL";;
        *"Mozilla Public License"*) fam="MPL";;
      esac
      # rider screen: non-licence prose BEFORE the grant
      rider="no"
      head3=$(printf '%s' "$text" | head -3 | tr -s '[:space:]' ' ')
      case "$head3" in
        *"Commercial"*|*"commercial"*|*"additional"*|*"Additional"*|*"except"*|*"Except"*) rider="CHECK";;
      esac
      echo "$repo|$br|$sp|$bytes|$fam|rider=$rider"
      found=1
    done
  done
  [ "$found" = "0" ] && echo "$repo|-|NONE-FOUND|0|NO-LICENCE-FILE(22 spellings x 2 branches)|rider=-"
done
