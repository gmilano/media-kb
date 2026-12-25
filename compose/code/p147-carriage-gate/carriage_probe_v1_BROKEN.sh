#!/usr/bin/env bash
# p147 carriage-layer provenance probe.
# Clones depth-1 (146-R5: git clone is a usable channel) and counts matches for
# provenance tokens, classified BY PATH (healthcare 3052-R2: path is the discriminant).
# Deletes each clone before the next (fixed disk allowance).
OUT="$1"; shift
: > "$OUT"
for repo in "$@"; do
  d=/tmp/p147probe/$(echo "$repo" | tr '/' '_')
  rm -rf "$d"
  if ! timeout 600 git clone -q --depth 1 "https://github.com/$repo" "$d" 2>/dev/null; then
    echo "$repo|CLONE-FAILED|-|-|-|-|-|-" >> "$OUT"; continue
  fi
  files=$(find "$d" -path "$d/.git" -prune -o -type f -print | wc -l | tr -d ' ')
  c2pa=$(grep -ril --exclude-dir=.git -e 'c2pa' "$d" 2>/dev/null | wc -l | tr -d ' ')
  jumbf=$(grep -ril --exclude-dir=.git -e 'jumbf' "$d" 2>/dev/null | wc -l | tr -d ' ')
  cc=$(grep -ril --exclude-dir=.git -e 'content credential' -e 'contentcredential' "$d" 2>/dev/null | wc -l | tr -d ' ')
  prov=$(grep -ril --exclude-dir=.git -e 'provenance' "$d" 2>/dev/null | wc -l | tr -d ' ')
  synth=$(grep -ril --exclude-dir=.git -e 'synthid' "$d" 2>/dev/null | wc -l | tr -d ' ')
  aigc=$(grep -ril --exclude-dir=.git -e 'aigc' "$d" 2>/dev/null | wc -l | tr -d ' ')
  echo "$repo|OK|files=$files|c2pa=$c2pa|jumbf=$jumbf|contentcred=$cc|provenance=$prov|synthid=$synth|aigc=$aigc" >> "$OUT"
  # record WHICH paths matched, for path-class triage
  grep -ril --exclude-dir=.git -e 'c2pa' -e 'jumbf' -e 'synthid' -e 'aigc' "$d" 2>/dev/null \
    | sed "s|$d/||" | head -40 | sed "s|^|$repo  MATCH  |" >> "${OUT}.paths"
  rm -rf "$d"
done
