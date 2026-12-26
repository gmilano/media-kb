#!/bin/bash
# 167-R5: normalise whitespace BEFORE matching the grant verb (a per-LINE grep fails on
# canonical MIT because the GitHub template breaks "to deal / in the Software" at col 76).
# 48-L3 / healthcare: raw is CASE-SENSITIVE, so sweep spellings, never one.
SPELLINGS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENSE-MIT LICENSE-APACHE COPYING COPYING.txt
LICENSE.MIT License license LICENSE.rst NOTICE LICENSE-2.0.txt"
for slug in "$@"; do
  echo "### $slug"
  found=0
  for br in main master; do
    for sp in $SPELLINGS; do
      url="https://raw.githubusercontent.com/$slug/$br/$sp"
      code=$(curl -sS -o /tmp/lic.$$ -w '%{http_code}' "$url")
      if [ "$code" = "200" ]; then
        n=$(wc -c < /tmp/lic.$$)
        title=$(grep -m1 -v '^[[:space:]]*$' /tmp/lic.$$ | cut -c1-72)
        # grant verb, whitespace-normalised (167-R5)
        verb=$(tr -s '[:space:]' ' ' < /tmp/lic.$$ | grep -c 'to deal in the Software without restriction')
        apache=$(tr -s '[:space:]' ' ' < /tmp/lic.$$ | grep -c 'Apache License')
        agpl=$(tr -s '[:space:]' ' ' < /tmp/lic.$$ | grep -c 'GNU AFFERO GENERAL PUBLIC LICENSE\|Affero')
        printf "  %-7s %-18s %7s B  mit_verb=%s apache=%s affero=%s  title=%s\n" "$br" "$sp" "$n" "$verb" "$apache" "$agpl" "$title"
        found=1
      fi
    done
    [ $found = 1 ] && break
  done
  [ $found = 0 ] && echo "  NO licence file found in $(echo $SPELLINGS|wc -w) spellings x2 branches"
  rm -f /tmp/lic.$$
done
