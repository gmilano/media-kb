#!/usr/bin/env bash
# pass 148 row verifier. Rules it obeys, each paid for by an earlier pass:
#  - 147-R3: ls-remote proves EXISTENCE, not identity -> licence bytes read at the CITED path.
#  - Pattern 414: collect EVERY licence spelling, never the first.
#  - 3052-R4 (healthcare): normalise whitespace BEFORE matching the grant verb.
#  - 145-R2: a grant verb is necessary, not sufficient -> report bytes so a rider shows up.
#  - 147-R2: no main/master two-branch probe; read at the resolved HEAD commit.
set -u
for repo in "$@"; do
  sha=$(git ls-remote "https://github.com/$repo" HEAD 2>/dev/null | cut -f1)
  if [ -z "$sha" ]; then echo "$repo -> ABSENT (no ref)"; continue; fi
  meta=$(gh api -X GET search/repositories -f q="repo:$repo" 2>/dev/null \
         | jq -r '.items[0] | "stars=\(.stargazers_count) badge=\(.license.spdx_id // "NOASSERTION") pushed=\(.pushed_at[0:10])"')
  echo "$repo  HEAD=${sha:0:12}  $meta"
  found=0
  for f in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENSE-MIT LICENSE-APACHE COPYING COPYING.txt license license.md LICENSE.rst; do
    code=$(curl -s -o /tmp/vl.$$ -w '%{http_code}' "https://raw.githubusercontent.com/$repo/$sha/$f")
    if [ "$code" = "200" ]; then
      b=$(wc -c < /tmp/vl.$$)
      verb=$(tr -s '[:space:]' ' ' < /tmp/vl.$$ | grep -o \
        -e 'to deal in the Software without restriction' \
        -e 'Licensed under the Apache License' \
        -e 'Redistribution and use in source and binary forms' \
        -e 'GNU GENERAL PUBLIC LICENSE' \
        -e 'GNU AFFERO GENERAL PUBLIC LICENSE' | head -1)
      echo "    $f = ${b} B :: verb='${verb:-<none matched>}'"
      found=1
    fi
  done
  [ "$found" = "0" ] && echo "    NO LICENCE FILE in 12 spellings"
  rm -f /tmp/vl.$$
done
