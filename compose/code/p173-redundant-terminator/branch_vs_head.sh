#!/usr/bin/env bash
# pass 173 — is `172-R2`'s remedy a SUPERSET of the defect it names?
# 172-R2 says: stop guessing master|main|develop, resolve HEAD. Measured here on all 147 catalogued
# repositories whose trunk is none of those three, in TWO modes on the SAME spelling list:
#   HEAD : the resolved default branch only  (172-R2's remedy, applied literally)
#   GUESS: main master develop only          (the reader 172-R2 condemns)
# A repository found by GUESS and missed by HEAD refutes the remedy as stated.
# 171-R1: curl only against raw.githubusercontent.com.
set -u
SP="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.txt license license.md licence LICENSE-MIT LICENSE-APACHE"
probe_one () {  # repo branch -> prints "spelling bytes" or nothing
  local repo="$1" br="$2" sp code tmp
  tmp=$(mktemp)
  for sp in $SP; do
    code=$(timeout 15 curl -s -o "$tmp" -w '%{http_code}' "https://raw.githubusercontent.com/$repo/$br/$sp" 2>/dev/null)
    if [ "$code" = "200" ] && [ -s "$tmp" ]; then echo "$sp $(wc -c < "$tmp")"; rm -f "$tmp"; return; fi
  done
  rm -f "$tmp"
}
row () {
  local repo="$1" head_br="$2" h="" g="" br
  h=$(probe_one "$repo" "$head_br")
  for br in main master develop; do g=$(probe_one "$repo" "$br"); [ -n "$g" ] && break; done
  printf '%s\t%s\t%s\t%s\n' "$repo" "$head_br" "${h:-NONE}" "${g:-NONE}"
}
export -f probe_one row; export SP
awk -F'\t' '{print $1"\t"$2}' "$1" | xargs -P 8 -L1 bash -c 'row "$@"' _
