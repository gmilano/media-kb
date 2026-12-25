#!/usr/bin/env bash
# front_v1 — pass 132. REPLACES Pattern 169 / badge_v1 for the repo-side case.
#
# badge_v1 greps a README for installer vocabulary (password, .zip, crack,
# setup.exe, archive password). On ClientBlue553/camera-bits-photo-mechanic it
# returns ZERO: the front moved every one of those words onto its GitHub Pages
# site and left a clean, plausible technical document in the repository.
#
# front_v1 does not read prose. It reads the RATIO of stars to engagement and
# the AGE, both of which are in search/repositories' own response:
#   age_days      — created_at to now
#   stars_per_day — stargazers / age_days
#   engagement    — forks + open_issues
# A genuine repository accumulates forks and issues alongside stars. A bought
# or botted star count arrives without either.
# FLAG when: stars >= 50 AND engagement == 0 AND stars_per_day >= 5
# Also reported (not flagged alone): topic_count >= 12 with the repo name
# repeated in the topics, and a homepage on *.github.io.
set -u
now=$(date +%s)
gh api -X GET search/repositories -f q="$1" -f sort=stars -f order=desc -f per_page="${2:-10}" \
  --jq '.items[] | [.full_name, (.license.spdx_id // "NONE"), .stargazers_count, .forks_count,
        .open_issues_count, .created_at, .pushed_at, (.topics|length), (.homepage // "-")] | @tsv' \
| while IFS=$'\t' read -r name lic stars forks iss created pushed ntop home; do
    c=$(date -d "$created" +%s 2>/dev/null || echo "$now")
    age=$(( (now - c) / 86400 )); [ "$age" -lt 1 ] && age=1
    spd=$(awk -v s="$stars" -v a="$age" 'BEGIN{printf "%.2f", s/a}')
    eng=$(( forks + iss ))
    flag="."
    awk -v s="$stars" -v e="$eng" -v r="$spd" 'BEGIN{exit !(s>=50 && e==0 && r>=5)}' && flag="🔴FRONT"
    case "$home" in *github.io*) flag="$flag +pages";; esac
    [ "$ntop" -ge 12 ] && flag="$flag +topics($ntop)"
    printf '%-46s %-12s %6s★ eng=%-5s age=%-5sd %7s★/d  %s\n' \
           "$name" "$lic" "$stars" "$eng" "$age" "$spd" "$flag"
  done
