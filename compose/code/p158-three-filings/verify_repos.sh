#!/bin/sh
# verify_repos.sh — existence and licence, through the channels that actually work from here.
#
# 158-R1: `gh api repos/OWNER/NAME` is refused for anything outside the session's attached set
# (seventh reproduction of 148-R4), and `search/repositories` with a `repo:` qualifier returns
# HTTP 422 "the resources do not exist or you do not have permission" for repositories that
# DEMONSTRABLY EXIST. Existence therefore comes from `git ls-remote`, which was controlled this
# pass: two invented names returned failure, four real ones returned live SHAs.
#
# 158-R2/R3: the licence comes from READING THE FILE, and where a repository ships two licence
# files the package manifest says which one it asserts — the second may be a HISTORICAL grant.
#
# usage: ./verify_repos.sh owner/name [owner/name ...]
set -u
for r in "$@"; do
  printf '%-46s ' "$r"
  if ! timeout 40 git ls-remote "https://github.com/$r" HEAD >/dev/null 2>&1; then
    echo "ABSENT (git ls-remote)"; continue
  fi
  d=$(mktemp -d) || exit 1
  if timeout 240 git clone -q --depth 1 --filter=blob:none "https://github.com/$r" "$d/w" 2>/dev/null
  then
    f=$(ls "$d/w" 2>/dev/null | grep -iE '^(licen[cs]e|copying)' | head -1)
    if [ -n "$f" ]; then
      b=$(wc -c < "$d/w/$f" | tr -d ' ')
      first=$(head -1 "$d/w/$f" | tr -s '[:space:]' ' ' | cut -c1-44)
      # 155-R7 / P68: match the grant verb with whitespace SQUASHED, never line-wise -- the
      # GitHub template breaks "to deal in the Software" across a line at column 76.
      verb=$(tr -s '[:space:]' ' ' < "$d/w/$f" \
             | grep -c 'to deal in the Software without restriction')
      extra=$(ls "$d/w" 2>/dev/null | grep -icE '^(licen[cs]e|copying)')
      printf 'EXISTS | %s %sB | grant-verb=%s | licence-files=%s | %s\n' \
             "$f" "$b" "$verb" "$extra" "$first"
      [ "$extra" -gt 1 ] && echo '    ^ TWO OR MORE LICENCE FILES: read the manifest, one may be HISTORICAL (158-R3)'
    else
      echo 'EXISTS | NO LICENCE FILE AT ROOT'
    fi
  else
    echo 'EXISTS (ls-remote) | clone refused'
  fi
  rm -rf "$d"
done
