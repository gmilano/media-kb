#!/usr/bin/env bash
# Pattern 414 CORRECTED: collect EVERY licence filename, never the first.
# 22 spellings x 2 default branches. British LICENCE included.
set -u
mkdir -p corpus
names="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt license license.md license.txt licence licence.md licence.txt LICENSE-MIT LICENSE-APACHE LICENSE.MIT LICENSE.Apache-2.0 COPYING COPYING.txt COPYRIGHT NOTICE LICENSE.rst LICENSE.APACHE2"
while read -r r; do
  [ -z "$r" ] && continue
  slug=$(echo "$r" | tr '/' '_')
  found=""
  for br in main master; do
    for n in $names; do
      tmp="/tmp/.lic.$$"
      code=$(curl -s -o "$tmp" -w '%{http_code}' "https://raw.githubusercontent.com/$r/$br/$n" 2>/dev/null)
      if [ "$code" = "200" ]; then
        bytes=$(wc -c < "$tmp" | tr -d ' ')
        cp "$tmp" "corpus/${slug}__${br}__${n}.txt"
        found="${found}${br}/${n}:${bytes} "
      fi
      rm -f "$tmp"
    done
  done
  if [ -n "$found" ]; then printf '%s\tFOUND\t%s\n' "$r" "$found"; else printf '%s\tABSENT\t22-spellings-x2-branches\n' "$r"; fi
done < census_repos.txt
