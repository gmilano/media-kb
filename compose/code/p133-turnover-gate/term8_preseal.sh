#!/usr/bin/env bash
# Seven-term pre-seal probe. T3 = headings count / content count.
# Content denominator EXCLUDES compose/predictions_*_scored.md (132-G0b).
cd /tmp/media-kb
FILES=$(find agents repos verticals intel compose -name '*.md' -not -name 'predictions_*_scored.md')
HFILES=$(find agents repos verticals intel compose -name '*.md')
probe () {
  local tok="$1"
  # hyphen-insensitive, word-bounded, case-insensitive
  local rx=$(printf '%s' "$tok" | sed -E 's/[ -]/[ _-]/g')
  local h=$(grep -hiEc "^#{1,6} .*\b${rx}\b" $HFILES 2>/dev/null | paste -sd+ | bc)
  local c=$(grep -hiE "\b${rx}\b" $FILES 2>/dev/null | wc -l)
  printf "%-34s headings=%-5s content=%s\n" "$tok" "${h:-0}" "$c"
}
echo "### CANDIDATE A — assistant editing, conform & the EDL"
for t in "assistant editor" "assistant editing" "conform" "EDL" "edit decision list" "AAF" "OTIO" "OpenTimelineIO" "offline edit" "online edit" "turnover" "pull list" "circled take" "dailies sync" "reconform"; do probe "$t"; done
echo
echo "### CANDIDATE B — music supervision & cue sheets"
for t in "cue sheet" "music supervisor" "music supervision" "sync licence" "sync license" "needle drop" "master use" "performing right" "PRO" "ISWC" "ISRC" "DDEX" "CWR" "music clearance"; do probe "$t"; done
