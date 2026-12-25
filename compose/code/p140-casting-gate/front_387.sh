#!/usr/bin/env bash
# Pass 140 -- Pattern 387 made mechanical: run a craft noun BARE and QUALIFIED,
# star-sorted, and print the repositories the qualifier DELETED.
# Usage: front_387.sh "<bare noun>" "<industry word>"
set -u
bare="$1"; qual="${2:-film} $1"
f1=$(mktemp); f2=$(mktemp)
gh api -X GET search/repositories -f q="$bare" -f sort=stars -f order=desc -f per_page=30 \
  --jq '.items[]|"\(.stargazers_count)\t\(.full_name)"' > "$f1" 2>/dev/null
gh api -X GET search/repositories -f q="$qual" -f sort=stars -f order=desc -f per_page=30 \
  --jq '.items[]|"\(.stargazers_count)\t\(.full_name)"' > "$f2" 2>/dev/null
nb=$(wc -l < "$f1"); nq=$(wc -l < "$f2")
echo "### bare=\"$bare\" ($nb returned)  qualified=\"$qual\" ($nq returned)"
echo "--- DELETED BY THE QUALIFIER (in bare, absent from qualified), top 6 by stars:"
comm -23 <(sort "$f1") <(sort "$f2") | sort -rn | head -6 | sed 's/^/    /'
echo "--- top star in each: bare=$(sort -rn "$f1"|head -1|cut -f1) qualified=$(sort -rn "$f2"|head -1|cut -f1)"
rm -f "$f1" "$f2"; echo
