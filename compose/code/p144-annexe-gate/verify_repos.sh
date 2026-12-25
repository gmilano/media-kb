#!/usr/bin/env bash
# p144 existence + stars/push verifier.
# Channels, per 143-R1: repos/{owner}/{repo} is SCOPED to this session's attached
# repositories and returns 403 otherwise, so it is NOT used here.
#   existence  -> git ls-remote            (unscoped)
#   stars/push -> search/repositories with a repo: qualifier (unscoped)
set -u
printf 'repo\texists\tstars\tpushed_at\tapi_licence\n'
while read -r r; do
  [ -z "$r" ] && continue
  if git ls-remote "https://github.com/$r" >/dev/null 2>&1; then ex=YES; else ex=GONE; fi
  j=$(gh api -X GET search/repositories -f q="repo:$r" 2>/dev/null \
      | jq -r '.items[0] | [(.stargazers_count|tostring),(.pushed_at|tostring)[0:10],(.license.spdx_id//"NONE")] | @tsv')
  [ -z "$j" ] && j=$'?\t?\t?'
  printf '%s\t%s\t%s\n' "$r" "$ex" "$j"
done < census_repos.txt
