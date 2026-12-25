#!/usr/bin/env bash
# Pass 141 — verify the trending claims the search channel returned, against the
# GitHub API.  Prints: full_name, stars, forks, licence (SPDX), last push.
# A claim with no repo behind it prints NOT_FOUND and is NOT published.
set -u
probe() {  # $1 = search query
  gh api -X GET search/repositories -f q="$1" -f per_page=5 \
    --jq '.total_count as $t | "QUERY: '"$1"'  total=\($t)",
          (.items[] | "  \(.full_name)\t\(.stargazers_count)*\t\(.forks_count)f\t\(.license.spdx_id // "NONE")\t\(.pushed_at[0:10])\t\(.description[0:60] // "")")' \
    2>/dev/null || echo "  QUERY FAILED: $1"
}
for q in "openmontage" "hyperframes" "openshorts" "cutscript video editor" \
         "open-sora" "shortgpt" "ai-video-production-editor"; do
  probe "$q"; echo
  sleep 2
done
