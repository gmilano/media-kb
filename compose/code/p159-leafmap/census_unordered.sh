#!/bin/sh
# p159 — the census run UNORDERED (159-P5a). 158-R4: a stars-ordered census is blind to
# whatever was published last week, because a 0-star repo is the last row and the first
# casualty of a per_page cut. Each query is run twice: default (relevance) and stars-desc,
# at the SAME per_page, so the difference is attributable to the ordering alone.
Q='transparency report generator|DSA transparency report|platform transparency report|article 28 transparency|transparency report schema'
echo "query | total | rows(relevance) | rows(stars-desc) | low-star rows cut by stars-order"
echo "---"
IFS='|'
for q in $Q; do
  tot=$(gh api -X GET search/repositories -f q="$q" -f per_page=1 --jq '.total_count' 2>/dev/null)
  gh api -X GET search/repositories -f q="$q" -f per_page=10 \
     --jq '.items[] | [.full_name,(.stargazers_count|tostring),(.license.spdx_id // "NONE"),.pushed_at[0:10]] | @tsv' \
     > /tmp/p159_rel.tsv 2>/dev/null
  gh api -X GET search/repositories -f q="$q" -f sort=stars -f order=desc -f per_page=10 \
     --jq '.items[] | [.full_name,(.stargazers_count|tostring),(.license.spdx_id // "NONE"),.pushed_at[0:10]] | @tsv' \
     > /tmp/p159_star.tsv 2>/dev/null
  cut -f1 /tmp/p159_rel.tsv | sort > /tmp/a; cut -f1 /tmp/p159_star.tsv | sort > /tmp/b
  cut=$(comm -23 /tmp/a /tmp/b | wc -l)
  printf '%-36s | %6s | %3s | %3s | %s\n' "$q" "$tot" "$(wc -l < /tmp/p159_rel.tsv)" "$(wc -l < /tmp/p159_star.tsv)" "$cut"
  echo "    relevance rows:"
  sed 's/^/      /' /tmp/p159_rel.tsv
  echo "    present in relevance, ABSENT from the stars-ordered window:"
  comm -23 /tmp/a /tmp/b | sed 's/^/      /'
  echo
done
