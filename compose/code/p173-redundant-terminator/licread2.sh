#!/usr/bin/env bash
# pass 173 — licread2: the 172-R2 fix PUT IN THE CALL PATH (166-R2).
# p171-as-of/licread.sh hardcodes `for br in main master develop`, which is the exact defect 172-R2
# named. It was published as a finding and never applied to the tool that produced it. This version
# RESOLVES HEAD first (`git ls-remote --symref`, 0.34 s) and reads only that branch, plus the three
# guesses as a fallback so the comparison is apples to apples.
# 167-R5: whitespace-normalise BEFORE matching a grant verb -- GitHub's MIT template breaks
# `to deal in the Software` across column 76.
# 171-R1: curl is used ONLY against raw.githubusercontent.com, where it was measured to
# discriminate 200 from 404; never against github.com, where it fails closed at 403.
set -u
repo="$1"
SPELLINGS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt license license.md
license.txt licence licence.txt COPYING COPYING.txt COPYING.md LICENSE-MIT LICENSE-APACHE
LICENSE-CODE LICENSE.rst Documents/LICENSE.txt docs/LICENSE"
classify () {
  local folded; folded=$(tr -s '[:space:]' ' ' < "$1")
  case "$folded" in
    *"GNU AFFERO GENERAL PUBLIC LICENSE"*) echo "AGPL-3.0";;
    *"GNU LESSER GENERAL PUBLIC LICENSE"*) echo "LGPL";;
    *"GNU GENERAL PUBLIC LICENSE"*) case "$folded" in *"Version 3"*) echo "GPL-3.0";; *"Version 2"*) echo "GPL-2.0";; *) echo "GPL-?";; esac;;
    *"This is free and unencumbered software released into the public domain"*) echo "Unlicense";;
    *"CC0 1.0 Universal"*) echo "CC0-1.0";;
    *"Creative Commons Attribution"*) case "$folded" in *NonCommercial*ShareAlike*) echo "CC-BY-NC-SA";; *NonCommercial*) echo "CC-BY-NC";; *NoDeriv*) echo "CC-BY-ND";; *ShareAlike*) echo "CC-BY-SA";; *) echo "CC-BY";; esac;;
    *"Mozilla Public License"*) echo "MPL-2.0";;
    *"Eclipse Public License"*) echo "EPL";;
    *"Apache License"*) case "$folded" in *"Version 2.0"*) echo "Apache-2.0";; *) echo "Apache-?";; esac;;
    *"to deal in the Software without restriction"*) echo "MIT";;
    *"Permission to use, copy, modify, and/or distribute this software"*) echo "ISC";;
    *"Redistribution and use in source and binary forms"*)
        # 173-R6: the CLEAR BSD. `ebu/ebu_adm_renderer` carries
        # "NO EXPRESS OR IMPLIED LICENSES TO ANY PARTY'S PATENT RIGHTS ARE GRANTED BY THIS LICENSE",
        # which is the whole commercial difference for a patent-dense immersive-audio renderer -- and
        # a title/grant-verb classifier erases it. GitHub's BADGE carried the distinction and this
        # KB's FILE reader did not, so here the badge is strictly MORE specific than the file read.
        case "$folded" in
          *"NO EXPRESS OR IMPLIED LICENSES TO ANY PARTY"*"PATENT RIGHTS ARE GRANTED"*) echo "BSD-3-Clause-Clear";;
          *"Neither the name"*) echo "BSD-3-Clause";;
          *) echo "BSD-2-Clause";;
        esac;;
    *"BOOST SOFTWARE LICENSE"*|*"Boost Software License"*) echo "BSL-1.0";;
    *) echo "UNREAD";;
  esac
}
head_br=$(timeout 25 git ls-remote --symref "https://github.com/$repo" HEAD 2>/dev/null | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
[ -z "$head_br" ] && { echo -e "$repo\tNORESOLVE\t-\t-\t-"; exit 0; }
tmp=$(mktemp -d); found=0
for br in "$head_br" main master develop; do
  for sp in $SPELLINGS; do
    url="https://raw.githubusercontent.com/$repo/$br/$sp"
    code=$(timeout 20 curl -s -o "$tmp/f" -w '%{http_code}' "$url" 2>/dev/null)
    if [ "$code" = "200" ] && [ -s "$tmp/f" ]; then
      b=$(wc -c < "$tmp/f"); fam=$(classify "$tmp/f")
      echo -e "$repo\t$head_br\t$br/$sp\t$fam\t$b"
      found=1; break 2
    fi
  done
done
[ "$found" = 0 ] && echo -e "$repo\t$head_br\tNO-GRANT-FILE\t-\t-"
rm -rf "$tmp"
