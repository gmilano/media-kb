#!/bin/sh
# verify_repos.sh — existence + licence-by-bytes for every repository pass 157 cites.
# `curl -sI` is NOT a verifier here (403 for everything, 15th consecutive pass): existence
# is `git ls-remote`, licence is the FILE READ in 22 spellings, because the API says
# NOASSERTION/NONE for both repositories this pass depends on.
set -u
for r in "$@"; do
  printf '%-42s ' "$r"
  if git ls-remote --exit-code "https://github.com/$r" HEAD >/dev/null 2>&1; then
    printf 'EXISTS  '
  else
    printf 'ABSENT\n'; continue
  fi
  t=$(mktemp -d); git clone -q --depth 1 "https://github.com/$r" "$t/c" 2>/dev/null
  found=
  for n in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt \
           License License.md License.txt Licence Licence.md Licence.txt \
           license license.md license.txt licence licence.md licence.txt \
           COPYING COPYING.txt NOTICE; do
    if [ -f "$t/c/$n" ]; then found="$found $n=$(wc -c < "$t/c/$n")B"; fi
  done
  [ -n "$found" ] && printf 'licence:%s\n' "$found" || printf 'NO LICENCE FILE in 22 spellings\n'
  rm -rf "$t"
done
