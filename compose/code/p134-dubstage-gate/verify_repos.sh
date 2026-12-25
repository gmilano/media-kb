#!/bin/bash
# Existence verification. git ls-remote ONLY -- curl -sI cannot discriminate (see README).
f="${1:-census_repos.txt}"; ok=0; n=0
while read -r r; do
  [ -z "$r" ] && continue; case "$r" in \#*) continue;; esac
  n=$((n+1))
  if git ls-remote --exit-code "https://github.com/$r" HEAD >/dev/null 2>&1; then
    ok=$((ok+1)); printf "OK    %s\n" "$r"
  else printf "FAIL  %s\n" "$r"; fi
done < "$f"
echo "--- $ok / $n verified"
