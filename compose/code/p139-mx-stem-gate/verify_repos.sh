#!/bin/sh
# Pass 139 -- URL verification. `curl -sI` is unusable as a verifier through this
# session's proxy (403 for everything, 20th consecutive pass), and the per-repository
# REST endpoints (repos/{owner}/{repo}/license, /contents) are refused for any
# repository outside the session's authorized set -- so the licence CANNOT be fetched
# by API here and MUST be read out of a clone. `git ls-remote --exit-code` is the only
# channel that decides existence. The last row is a deliberate known-absent control:
# without it, a proxy refusal and a real absence look identical (`134`'s twelve
# manufactured licence absences).
while read -r r; do
  if git ls-remote --exit-code "https://github.com/$r" HEAD >/dev/null 2>&1
  then echo "  PRESENT  $r"; else echo "  ABSENT   $r"; fi
done < "$(dirname "$0")/census_repos.txt"
