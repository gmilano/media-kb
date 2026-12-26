#!/usr/bin/env bash
# 174-P9 -- existence read on the AUTHORITATIVE channel. 174-R2: `search/repositories` is
# authoritative on NOTHING (INN/largo exists and 422s); `git ls-remote` resolves a repository
# even under a REDIRECT from an old name (147-R3), and answers `could not read Username` when
# there is nothing to resolve. Three-way, and the control row is PRINTED (168-R1).
set -u
while read -r s; do
  [ -z "${s:-}" ] && continue
  out=$(GIT_TERMINAL_PROMPT=0 git ls-remote --symref "https://github.com/$s" HEAD 2>&1 | head -1)
  case "$out" in
    ref:*) st=ALIVE; br=$(echo "$out" | awk '{sub("refs/heads/","",$2); print $2}');;
    *Username*|*not\ found*|*denied*|*fatal*) st=DEAD; br="-";;
    *) st=OTHER; br="$out";;
  esac
  echo -e "$st\t$s\t$br"
done < cited.txt
