#!/usr/bin/env bash
# pass 174, nomination 4 -- last-push dates for the 147 non-standard trunks.
# 174-R2: `search/repositories` with `repo:` WORKS. Pass 173 declared it 422s on a live
# repository and called nomination 4 unpayable; the 422 discriminates EXISTENCE, not the
# qualifier -- a real owner with a fake repo 422s, four live repos answer total_count 1.
set -u
while IFS=$'\t' read -r slug trunk rest; do
  [ -z "${slug:-}" ] && continue
  p=$(gh api -X GET search/repositories -f q="repo:$slug" --jq '.items[0].pushed_at' 2>/dev/null)
  echo -e "$slug\t$trunk\t${p:-UNRESOLVED}"
  sleep 2
done < <(cut -f1,2 ../p173-redundant-terminator/branch_vs_head.tsv)
