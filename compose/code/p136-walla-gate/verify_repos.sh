#!/usr/bin/env bash
# p136: existence verification. git ls-remote --exit-code is the ONLY test this KB accepts.
# curl -sI is NOT a verifier (16th pass): it returns 403 for real AND nonexistent repos,
# and `curl -sI URL | head -1` prints the proxy's CONNECT 200 for both.
# The last line of census_repos.txt is a deliberate KNOWN-ABSENT control (133-R2 / 134-R4).
while read -r r; do
  [ -z "$r" ] && continue
  if git ls-remote --exit-code "https://github.com/$r" HEAD >/dev/null 2>&1; then
    printf 'EXISTS   %s\n' "$r"
  else
    printf 'ABSENT   %s\n' "$r"
  fi
done < "$(dirname "$0")/census_repos.txt"
