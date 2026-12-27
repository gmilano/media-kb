#!/usr/bin/env bash
# pass 175 verification: existence by `git ls-remote` (NEVER as proof of the current NAME, 147-R3),
# licence by READING the file (171-R1: curl only against raw), metadata by `search/repositories`.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"; out="$HERE/lic175"; mkdir -p "$out"
slug="$1"
head=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
[ -z "$head" ] && { printf '%s\tNO-LS-REMOTE\t-\t-\t-\t-\n' "$slug"; exit 0; }
safe=$(echo "$slug" | tr '/' '_'); found=""; fbytes=0; fspell="-"
for sp in LICENSE LICENSE.md LICENSE.txt LICENCE LICENSE-MIT COPYING LICENSE.APACHE LICENSE.GPL; do
  code=$(curl -s -o "$out/$safe.tmp" -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$head/$sp" 2>/dev/null)
  if [ "$code" = "200" ] && [ -s "$out/$safe.tmp" ]; then
    mv "$out/$safe.tmp" "$out/$safe"; fspell="$sp"; fbytes=$(wc -c < "$out/$safe"); found=yes; break
  fi
  rm -f "$out/$safe.tmp"
done
[ -z "$found" ] && { printf '%s\t%s\tNO-LICENCE-FILE\t-\t0\t-\n' "$slug" "$head"; exit 0; }
fam=$(tr -s '[:space:]' ' ' < "$out/$safe" | grep -o -i -m1 -E 'to deal in the Software without restriction|Apache License, Version 2\.0|GNU AFFERO GENERAL PUBLIC LICENSE|GNU GENERAL PUBLIC LICENSE Version 3|GNU GENERAL PUBLIC LICENSE Version 2|Mozilla Public License|Redistribution and use in source and binary forms|CC0 1\.0 Universal|all rights reserved' | head -1)
[ -z "$fam" ] && fam="NO-GRANT-VERB"
printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$head" "$fspell" "$fbytes" "$fam" "ok"
