#!/usr/bin/env bash
# Pass 149 — the post-packager signer, measured.
# ARM BEFORE: sign the progressive file, THEN package.   ARM AFTER: package, THEN sign init+fragments.
# Validation is always by c2pa-rs Reader, never by byte-presence (148-R2).
set -u
BIN=/tmp/p149-build/c2pa-rs/target/release/examples/p149_arms
LAB=/tmp/p149-exp/lab
SRC=/tmp/p149-exp/src/source.mp4
rm -rf "$LAB"; mkdir -p "$LAB"; cd "$LAB" || exit 1

echo "=============== CONTROL 0: sign progressive, validate progressive ==============="
$BIN sign-progressive "$SRC" "$LAB/signed.mp4" && $BIN validate-file "$LAB/signed.mp4"

echo
echo "=============== ARM BEFORE: sign -> package ==============="
for prof in hlsB dashC; do
  mkdir -p "$LAB/before_$prof"
  case $prof in
    hlsB)  ffmpeg -nostdin -loglevel error -i "$LAB/signed.mp4" -c copy -f hls \
             -hls_segment_type fmp4 -hls_time 2 -hls_list_size 0 \
             -hls_fmp4_init_filename init.mp4 \
             -hls_segment_filename "$LAB/before_$prof/seg%d.m4s" -y "$LAB/before_$prof/out.m3u8" ;;
    dashC) ffmpeg -nostdin -loglevel error -i "$LAB/signed.mp4" -c copy -f dash \
             -seg_duration 2 -use_template 0 -use_timeline 0 -y "$LAB/before_$prof/out.mpd" ;;
  esac
  echo "--- $prof ffmpeg exit=$?"
  init=$(ls "$LAB/before_$prof"/init*.mp4 "$LAB/before_$prof"/init*.m4s 2>/dev/null | head -1)
  frags=$(ls "$LAB/before_$prof"/*.m4s 2>/dev/null | grep -v 'init' | sort -V)
  echo "--- $prof init=$(basename "${init:-NONE}") fragments=$(echo "$frags" | grep -c . )"
  if [ -n "${init:-}" ] && [ -n "$frags" ]; then
    $BIN validate-frag "$init" $frags
  else
    echo "ARM=before_$prof"; echo "STATE=NO_CMAF_OUTPUT"
  fi
  echo
done

echo "=============== ARM AFTER: package -> sign ==============="
for prof in hlsB dashC; do
  mkdir -p "$LAB/pkg_$prof"
  case $prof in
    hlsB)  ffmpeg -nostdin -loglevel error -i "$SRC" -c copy -f hls \
             -hls_segment_type fmp4 -hls_time 2 -hls_list_size 0 \
             -hls_fmp4_init_filename init.mp4 \
             -hls_segment_filename "$LAB/pkg_$prof/seg%d.m4s" -y "$LAB/pkg_$prof/out.m3u8" ;;
    dashC) ffmpeg -nostdin -loglevel error -i "$SRC" -c copy -f dash \
             -seg_duration 2 -use_template 0 -use_timeline 0 -y "$LAB/pkg_$prof/out.mpd" ;;
  esac
  echo "--- $prof package exit=$?"
  init=$(ls "$LAB/pkg_$prof"/init*.mp4 "$LAB/pkg_$prof"/init*.m4s 2>/dev/null | head -1)
  nfrag=$(ls "$LAB/pkg_$prof"/*.m4s 2>/dev/null | grep -v init | wc -l)
  echo "--- $prof init=$(basename "${init:-NONE}") fragments=$nfrag"
  [ -z "${init:-}" ] && { echo "ARM=after_$prof"; echo "STATE=NO_CMAF_OUTPUT"; echo; continue; }
  ext="${init##*.}"
  globpat=$(ls "$LAB/pkg_$prof"/*.m4s 2>/dev/null | grep -v init | head -1 | xargs -r basename | sed 's/[0-9]\+\.m4s$/*.m4s/')
  echo "--- $prof fragment glob: $globpat"
  $BIN sign-fragmented "$init" "$LAB/pkg_$prof/$globpat" "$LAB/after_$prof"
  echo "--- $prof sign exit=$?"
  ls -la "$LAB/after_$prof" 2>/dev/null | head -5
  sinit=$(ls "$LAB/after_$prof"/init*.$ext 2>/dev/null | head -1)
  sfrags=$(ls "$LAB/after_$prof"/*.m4s 2>/dev/null | grep -v init | sort -V)
  if [ -n "${sinit:-}" ] && [ -n "$sfrags" ]; then
    $BIN validate-frag "$sinit" $sfrags
  else
    echo "ARM=after_$prof"; echo "STATE=NO_SIGNED_OUTPUT"
  fi
  echo
done
