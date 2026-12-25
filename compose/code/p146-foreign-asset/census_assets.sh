#!/usr/bin/env bash
# p146 — does ANY asset in the wild carry the Annex E field?
# Pass 145 read only fixtures this KB wrote, so "correct" meant "self-consistent".
# This clones the five implementer repos and scans every committed image/video
# at BYTE level (reader-independent, so a broken reader cannot manufacture a zero)
# for the TC260 namespace, then counts how many carry ANY XMP at all as a control.
# Without that control a container that cannot carry XMP and one that simply
# does not carry the field look identical.
# Usage: ./census_assets.sh <workdir>
set -u
W="${1:-./quarantine}"; mkdir -p "$W"; cd "$W"
REPOS="wangzhishou/OneBox AiyaFun/beacon 3078024889/lingxi-quantum rsfree/qwen2api zerone-agents/agent-runtime xixihhhh/clipforge"
for r in $REPOS; do d=$(echo "$r" | tr '/' '_'); [ -d "$d" ] || git clone -q --depth 1 "https://github.com/$r" "$d" 2>/dev/null; done
printf "repo\tassets\twith_xmp\twith_annexe\n"
for d in */; do
  find_args=( -type f \( -iname '*.png' -o -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.mp4' -o -iname '*.mov' \) -not -path '*/.git/*' )
  tot=$(find "$d" "${find_args[@]}" | wc -l)
  if [ "$tot" -eq 0 ]; then printf "%s\t0\t-\t-\n" "${d%/}"; continue; fi
  xmp=$(find "$d" "${find_args[@]}" -print0 | xargs -0 grep -l -a 'adobe:ns:meta' 2>/dev/null | wc -l)
  ae=$(find "$d" "${find_args[@]}" -print0 | xargs -0 grep -l -a -e 'TC260' -e 'ContentProducer' 2>/dev/null | wc -l)
  printf "%s\t%s\t%s\t%s\n" "${d%/}" "$tot" "$xmp" "$ae"
done
