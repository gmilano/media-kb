#!/usr/bin/env bash
# p146 — the container x key-class matrix.
# Measures which metadata key classes survive which containers, with ffmpeg.
# Pass 145 concluded "the ISO-BMFF family silently refuses the field". That is true
# ONLY for CUSTOM keys. Standard tags survive. This script proves both, plus the
# Matroska case-folding hazard and the MPEG-TS total refusal.
# Usage: ./container_matrix.sh   (writes matrix.tsv)
set -u
base=$(mktemp -d)/base.mp4; mkdir -p "$(dirname "$base")"
ffmpeg -loglevel error -f lavfi -i color=c=black:s=128x128:d=1 -c:v libx264 -pix_fmt yuv420p "$base" -y
printf "container\tcustom_key_Label\tstandard_key_comment\tcase_folded\n" > matrix.tsv
for ext in mp4 mov mkv webm avi ts; do
  out="$(dirname "$base")/m.$ext"; rm -f "$out"
  if [ "$ext" = "webm" ]; then
    ffmpeg -loglevel error -i "$base" -c:v libvpx -b:v 50k -metadata "Label=1" -metadata "comment=AIGC=1" "$out" -y 2>/dev/null
  else
    ffmpeg -loglevel error -i "$base" -c copy -metadata "Label=1" -metadata "comment=AIGC=1" "$out" -y 2>/dev/null
  fi
  [ ! -f "$out" ] && { printf "%s\tMUX_FAILED\tMUX_FAILED\t-\n" "$ext" >> matrix.tsv; continue; }
  tags=$(ffprobe -loglevel error -show_entries format_tags -of default=noprint_wrappers=1 "$out" 2>/dev/null)
  lab=$(echo "$tags" | grep -i '^TAG:label=' | head -1)
  com=$(echo "$tags" | grep -i '^TAG:comment=' | head -1)
  # case folding: did the key come back in a different case than written?
  folded="no"; echo "$tags" | grep -q '^TAG:LABEL=' && folded="YES(upper)"
  printf "%s\t%s\t%s\t%s\n" "$ext" "${lab:-DROPPED}" "${com:-DROPPED}" "$folded" >> matrix.tsv
done
cat matrix.tsv
