#!/usr/bin/env bash
# Pass 149 — THE FILENAME GATE. Self-contained; produces the pass's headline.
#
# Claim measured: a byte-identical CMAF init segment validates as `Trusted` when it is
# named `.mp4` and returns `type is unsupported` when it is named `.m4s`. ffmpeg's DASH
# muxer names init segments `.m4s` by default, so the duty is decided by a FILENAME.
#
# Needs: ffmpeg, and the p149_arms binary built from c2pa-rs (see README).
set -u
BIN="${P149_BIN:-/tmp/p149-build/c2pa-rs/target/release/examples/p149_arms}"
LAB="${1:-/tmp/p149-filename-gate}"
[ -x "$BIN" ] || { echo "FATAL: p149_arms not at $BIN — set P149_BIN"; exit 2; }
rm -rf "$LAB"; mkdir -p "$LAB/pkg" "$LAB/signed" || exit 1

echo "### 1. source asset"
ffmpeg -nostdin -loglevel error -y -f lavfi -i "testsrc2=size=640x360:rate=30:duration=12" \
  -f lavfi -i "sine=frequency=440:duration=12" -c:v libx264 -preset ultrafast -g 60 \
  -keyint_min 60 -sc_threshold 0 -pix_fmt yuv420p -c:a aac -b:a 64k "$LAB/source.mp4" || exit 1

echo "### 2. package to DASH (ffmpeg names the init segment .m4s — this is the default, not a trick)"
ffmpeg -nostdin -loglevel error -i "$LAB/source.mp4" -c copy -f dash -seg_duration 2 \
  -use_template 0 -use_timeline 0 -y "$LAB/pkg/out.mpd" || exit 1
ls "$LAB/pkg" | head -4

echo
echo "### 3. offer the DASH init segment to the signer AS PACKAGED (.m4s)"
$BIN sign-fragmented "$LAB/pkg/init-stream0.m4s" "$LAB/pkg/chunk-stream0-*.m4s" "$LAB/signed/raw" 2>&1 | sed 's/^/    /'

echo
echo "### 4. the ONLY change: copy the SAME BYTES to a .mp4 name"
cp "$LAB/pkg/init-stream0.m4s" "$LAB/pkg/init-stream0.mp4"
cmp -s "$LAB/pkg/init-stream0.m4s" "$LAB/pkg/init-stream0.mp4" \
  && echo "    byte-identical: YES" || { echo "    byte-identical: NO — ABORT"; exit 1; }
sha256sum "$LAB/pkg/init-stream0.m4s" "$LAB/pkg/init-stream0.mp4" | sed 's/^/    /'
$BIN sign-fragmented "$LAB/pkg/init-stream0.mp4" "$LAB/pkg/chunk-stream0-*.m4s" "$LAB/signed/renamed" 2>&1 | sed 's/^/    /'

SINIT=$(find "$LAB/signed/renamed" -name 'init-stream0.mp4' | head -1)
SFRAGS=$(find "$LAB/signed/renamed" -name 'chunk-stream0-*.m4s' | sort -V)
[ -n "$SINIT" ] || { echo "FATAL: nothing signed"; exit 1; }

echo
echo "### 5. validate the signed asset under BOTH names — same bytes, two verdicts"
echo "--- as .mp4 (control)"
$BIN validate-frag "$SINIT" $SFRAGS 2>&1 | sed 's/^/    /'
DEPLOY="$LAB/deploy"; mkdir -p "$DEPLOY"
cp "$SINIT" "$DEPLOY/init-stream0.m4s"; cp $SFRAGS "$DEPLOY/"
echo "--- as .m4s (what a DASH packager actually ships)"
$BIN validate-frag "$DEPLOY/init-stream0.m4s" $(ls "$DEPLOY"/chunk-stream0-*.m4s | sort -V) 2>&1 | sed 's/^/    /'
echo
echo "### VERDICT: if step 5 prints Trusted then type-is-unsupported, the gate is the FILENAME."
