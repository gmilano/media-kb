#!/usr/bin/env bash
# p147 licence prober REVISION 2.
# v1 defect (caught by this pass's own control, 147-R2): probing 'main' and 'master' is NOT a
# two-branch probe. GitHub serves a permanent redirect for a renamed branch, so on any repo
# renamed master->main, raw returns 200 for a 'master' that has NO ref -- the probe reads the
# default branch twice and then CITES A PATH THAT DOES NOT EXIST.
# v2 resolves the real default branch with ls-remote --symref and probes THAT. One extra call.
SPELLINGS="LICENSE LICENSE.txt LICENSE.md LICENCE LICENCE.txt LICENCE.md license license.txt license.md licence licence.txt licence.md LICENSE-MIT LICENSE-APACHE COPYING COPYING.txt copying NOTICE LICENSE.rst"
for repo in "$@"; do
  def=$(timeout 60 git ls-remote --symref "https://github.com/$repo" HEAD 2>/dev/null | awk '/^ref:/{sub("refs/heads/","",$2);print $2;exit}')
  [ -z "$def" ] && { echo "$repo|NO-DEFAULT-BRANCH-RESOLVED"; continue; }
  found=0
  for sp in $SPELLINGS; do
    body=$(curl -s --max-time 20 -w '\n%{http_code}' "https://raw.githubusercontent.com/$repo/$def/$sp" 2>/dev/null)
    [ "$(printf '%s' "$body" | tail -1)" != "200" ] && continue
    text=$(printf '%s' "$body" | sed '$d'); bytes=$(printf '%s' "$text" | wc -c | tr -d ' ')
    flat=$(printf '%s' "$text" | tr -s '[:space:]' ' ')
    fam="UNKNOWN"
    case "$flat" in
      *"to deal in the Software without restriction"*) fam="MIT";;
      *"Apache License"*"Version 2.0"*) fam="Apache-2.0";;
      *"Redistribution and use in source and binary forms"*) fam="BSD";;
      *"GNU AFFERO GENERAL PUBLIC LICENSE"*) fam="AGPL-3.0";;
      *"GNU LESSER GENERAL PUBLIC LICENSE"*) fam="LGPL";;
      *"GNU GENERAL PUBLIC LICENSE"*) fam="GPL";;
      *"Mozilla Public License"*) fam="MPL";;
    esac
    echo "$repo|branch=$def|$sp|${bytes}B|$fam"; found=1
  done
  [ "$found" = "0" ] && echo "$repo|branch=$def|NO-LICENCE-FILE(19 spellings, real default branch)"
done
