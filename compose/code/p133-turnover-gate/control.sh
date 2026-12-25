#!/usr/bin/env bash
# 132 defect 2: a negative control must be GENERATED, not composed.
# Composed controls (zzzz.../nonexistent/qqq) live in other people's test
# corpora -- the retired `zzzznonexistenttokenqqq` had a floor of 4.
tok=$(LC_ALL=C tr -dc 'a-z' < /dev/urandom | head -c 13)
echo "control token: $tok"
gh api -X GET search/repositories -f q="$tok" -f per_page=1 --jq '"total_count="+(.total_count|tostring)'
echo "expect 0; anything else means the control is contaminated -- regenerate and retire this one"
