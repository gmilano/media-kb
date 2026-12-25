#!/bin/sh
# Pass 143 — verify every repo this pass CITES, before it is written into a table.
# Channels, in this order and all of them required:
#   existence : git ls-remote                     (works for any public repo)
#   stars     : search/repositories repo: qualifier (UNSCOPED channel)
#   licence   : raw.githubusercontent.com, 22 spellings, BOTH default branches,
#               read BY BYTES -- never from a badge
# 🔴 `repos/{owner}/{repo}` is NOT used: it is 403 for every repo this session has
#    not attached, which is all of them but two. That is this pass's `143-R1`.
OUT="$(dirname "$0")/cited_verified.tsv"
printf 'repo\texists\tstars\tpushed\tlicence_file\tbytes\tverdict\n' > "$OUT"
while read -r R; do
  [ -z "$R" ] && continue
  EX=NO; timeout 25 git ls-remote "https://github.com/$R" HEAD >/dev/null 2>&1 && EX=YES
  if [ "$EX" = "NO" ]; then
    printf '%s\tNO\t-\t-\t-\t-\tGONE\n' "$R" >> "$OUT"; continue
  fi
  META=$(gh api -X GET search/repositories -f q="repo:$R" \
         --jq '.items[0] | "\(.stargazers_count)\t\(.pushed_at[0:10])"' 2>/dev/null)
  [ -z "$META" ] && META="?\t?"
  LF="-"; LB="-"
  for B in main master; do
    [ "$LF" != "-" ] && break
    for F in LICENSE LICENSE.txt LICENSE.md LICENCE LICENCE.txt LICENCE.md \
             license license.txt license.md licence licence.txt licence.md \
             LICENSE-MIT LICENSE-APACHE LICENSE.rst COPYING COPYING.txt \
             COPYRIGHT NOTICE LICENSE.Apache-2.0 LICENSE.MIT LICENSE-2.0.txt; do
      C=$(curl -s -o /tmp/vc -w '%{http_code}' \
          "https://raw.githubusercontent.com/$R/$B/$F" 2>/dev/null)
      if [ "$C" = "200" ] && [ -s /tmp/vc ]; then
        LF="$F"; LB=$(wc -c < /tmp/vc | tr -d ' ')
        # classify by the GRANT VERB, with the whitespace fix the fleet learned the
        # hard way: the GitHub template breaks `to deal in the Software` across a
        # line, so a line-wise grep deletes genuine MIT. Collapse whitespace first.
        FLAT=$(tr -s '[:space:]' ' ' < /tmp/vc)
        case "$FLAT" in
          *"to deal in the Software without restriction"*) V=MIT ;;
          *"Apache License"*"Version 2.0"*)                 V=Apache-2.0 ;;
          *"GNU AFFERO"*)                                   V=AGPL ;;
          *"GNU LESSER"*)                                   V=LGPL ;;
          *"GNU GENERAL PUBLIC"*)                           V=GPL ;;
          *"Mozilla Public License"*)                       V=MPL-2.0 ;;
          *"Redistribution and use in source and binary"*)  V=BSD ;;
          *"CC0"*|*"Creative Commons"*)                     V=CC ;;
          *)                                                V="UNCLASSIFIED" ;;
        esac
        break
      fi
    done
  done
  [ "$LF" = "-" ] && V="NO-LICENCE-FILE(22 spellings, both branches)"
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$R" "$EX" "$META" "$LF" "$LB" "$V" >> "$OUT"
  sleep 2
done < "$1"
rm -f /tmp/vc
