#!/usr/bin/env bash
# 145-R1: existence by ls-remote (NOT repos/{owner}/{repo}); stars/push by search/repositories.
set -u
while read -r r; do
  [ -z "$r" ] && continue
  if timeout 30 git ls-remote --exit-code "https://github.com/$r" HEAD >/dev/null 2>&1; then ex="EXISTS"; else ex="GONE"; fi
  meta=$(gh api -X GET search/repositories -f q="repo:$r" -f per_page=1 2>/dev/null | python3 -c "
import json,sys
try:
    d=json.load(sys.stdin); it=d.get('items') or []
    if it:
        i=it[0]
        print(f\"{i['stargazers_count']}\t{(i.get('pushed_at') or '')[:10]}\t{i.get('license') and i['license'].get('spdx_id') or 'none'}\")
    else: print('?\t?\t?')
except Exception: print('?\t?\t?')
")
  printf '%s\t%s\t%s\n' "$r" "$ex" "$meta"
  sleep 2
done < census_repos.txt
