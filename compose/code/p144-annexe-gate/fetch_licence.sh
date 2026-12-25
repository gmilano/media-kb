#!/usr/bin/env bash
# 22 spellings x 2 default branches (Pattern 412 step 1). British LICENCE included.
set -u
mkdir -p corpus
names="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt license license.md license.txt licence licence.md licence.txt LICENSE-MIT LICENSE-APACHE LICENSE.MIT LICENSE.Apache-2.0 COPYING COPYING.txt COPYRIGHT NOTICE LICENSE.rst LICENSE.APACHE2"
while read -r r; do
  [ -z "$r" ] && continue
  out="corpus/$(echo "$r" | tr '/' '_')__LICENCE.txt"
  got=""
  for br in main master; do
    for n in $names; do
      code=$(curl -s -o "/tmp/.lic.$$" -w '%{http_code}' "https://raw.githubusercontent.com/$r/$br/$n")
      if [ "$code" = "200" ]; then mv "/tmp/.lic.$$" "$out"; got="$br/$n"; break; fi
    done
    [ -n "$got" ] && break
  done
  rm -f "/tmp/.lic.$$"
  if [ -n "$got" ]; then printf '%s\tFOUND\t%s\n' "$r" "$got"; else printf '%s\tABSENT\t22-spellings-x2-branches\n' "$r"; fi
done < census_repos.txt
