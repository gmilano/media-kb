#!/usr/bin/env bash
# p150 — THE ONE-FLAG REMEDY, tested rather than asserted.
# `150-P1` refuted the "industry default" framing: `.m4s` on the init segment is an ffmpeg default.
# If that is right, the remedy for a client is one flag, and this script is the proof it works.
# Run from this directory.  Requires: LAB_DIR (writable), and src.mp4 already built there.
set -u
LAB="${LAB_DIR:?set LAB_DIR}"
cd "$LAB" || exit 1
rm -rf ff_fixed && mkdir -p ff_fixed
ffmpeg -nostdin -v error -y -i src.mp4 -c copy \
  -init_seg_name 'init-stream$RepresentationID$.mp4' \
  -f dash ff_fixed/manifest.mpd 2>ff_fixed/err.txt
echo "ffmpeg(with -init_seg_name) exit=$?"
echo "files: $(find ff_fixed -type f ! -name err.txt | sed 's|ff_fixed/||' | sort | tr '\n' ' ')"
# Does the MANIFEST still point at the file it wrote? A rename that breaks the manifest is not a fix.
echo "manifest initialization= line:"
grep -o 'initialization="[^"]*"' ff_fixed/manifest.mpd | sort -u
