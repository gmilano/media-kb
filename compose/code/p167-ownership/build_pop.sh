#!/bin/bash
# Pass 167 — rebuild the localisation population.
# 166-R10: NEVER a star floor AND a licence filter in the same probe. Star floor only;
# licence is classified from the payload afterwards so the probe can always say which
# qualifier produced a number.
out=pop_raw.jsonl; : > "$out"
for term in dubbing subtitling subtitle dub voiceover "voice cloning" "speech translation"; do
  for page in 1 2 3 4 5 6 7 8 9 10; do
    n=$(gh api -X GET search/repositories -f q="$term stars:>=100" -f per_page=100 -f page=$page \
        --jq '.items[] | {slug:.full_name, owner:.owner.login, otype:.owner.type, stars:.stargazers_count, lic:(.license.spdx_id // "NONE"), desc:.description, pushed:.pushed_at, term:"'"$term"'"} | tostring' 2>/dev/null | tee -a "$out" | wc -l)
    [ "$n" -lt 100 ] && break
    sleep 2
  done
  echo "term=$term done"
done
wc -l "$out"
