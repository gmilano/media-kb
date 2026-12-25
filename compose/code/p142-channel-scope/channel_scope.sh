#!/bin/sh
# 142-P6 — is `search/repositories` confirmable? Pass 141 predicted search OVER-reports
# (a result that ls-remote cannot find). This tests BOTH directions.
#
# Channel A: search/repositories  (UNSCOPED — reaches any public repo)
# Channel B: git ls-remote        (existence)
# Channel C: raw.githubusercontent.com GET  (content)
# Channel D: gh api repos/{o}/{r} (SCOPED — refused outside the session's repo set)
set -u
echo "=== A->B: 20 search results, each checked by ls-remote + raw GET ==="
printf '%-46s %-10s %-10s %-8s\n' REPO SEARCH LS-REMOTE RAW
gh api 'search/repositories?q=content+credentials+provenance+c2pa&sort=stars&per_page=20' \
  --jq '.items[] | "\(.full_name)\t\(.stargazers_count)\t\(.license.spdx_id // "NONE")\t\(.default_branch)\t\(.pushed_at[0:10])"' \
  > search_results.tsv 2>/dev/null
CONF=0; TOT=0
while IFS="$(printf '\t')" read -r REPO STARS LIC BR PUSH; do
  [ -z "$REPO" ] && continue
  TOT=$((TOT+1))
  if timeout 30 git ls-remote "https://github.com/$REPO" HEAD >/dev/null 2>&1; then LS=OK; else LS=FAIL; fi
  RAW=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$REPO/$BR/README.md")
  [ "$LS" = OK ] && CONF=$((CONF+1))
  printf '%-46s %-10s %-10s %-8s %s %s %s\n' "$REPO" "${STARS}*" "$LS" "$RAW" "$LIC" "$BR" "$PUSH"
done < search_results.tsv
echo
echo "confirmed by ls-remote: $CONF / $TOT"
echo
echo "=== B->A: repos that EXIST but search cannot see (the INVERSE direction) ==="
printf '%-56s %-11s %s\n' REPO LS-REMOTE "SEARCH user:<org> LISTS IT?"
LISTED=$(gh api 'search/repositories?q=user%3Acreator-assertions&per_page=50' --jq '.items[].full_name' 2>/dev/null)
for R in creator-assertions/identity-assertion \
         creator-assertions/training-and-data-mining-assertion \
         creator-assertions/metadata-assertion \
         creator-assertions/creator-assertions.github.io \
         creator-assertions/antora-ui; do
  if timeout 30 git ls-remote "https://github.com/$R" HEAD >/dev/null 2>&1; then LS=EXISTS; else LS=absent; fi
  if echo "$LISTED" | grep -qx "$R"; then SEEN=yes; else SEEN="NO"; fi
  printf '%-56s %-11s %s\n' "$R" "$LS" "$SEEN"
done
echo
echo "search/repositories user:creator-assertions total_count = $(gh api 'search/repositories?q=user%3Acreator-assertions' --jq '.total_count' 2>/dev/null)"
echo
echo "=== D: per-repo API read, for a repo outside the session's set ==="
gh api 'repos/creator-assertions/identity-assertion' --jq '.full_name' 2>&1 | head -2
