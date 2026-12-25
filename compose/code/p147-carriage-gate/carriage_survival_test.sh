#!/usr/bin/env bash
# p147 CARRIAGE SURVIVAL TEST — the instrument that produced this pass's headline.
# Builds an asset carrying a real C2PA 'uuid' box, runs it through four delivery
# profiles, and reports which of them preserve the field.
#
# Result on ffmpeg 6.1.1 (2026-12-25): ALL FOUR DESTROY IT, EXIT CODE 0 IN EVERY CASE.
# Eyevinn/mp4ff (MIT) preserves it byte-for-byte: see mp4ff_roundtrip.go.
set -u
LAB=${1:-/tmp/p147lab}
# Resolve the helper to an ABSOLUTE path BEFORE cd. (Third instrument defect of this pass,
# caught by running the shipped copy from its published location: a relative "$(dirname $0)"
# is resolved against $LAB after the cd, so every ffmpeg step got no input file and the
# report printed a clean, entirely empty result. An instrument that fails SILENTLY and
# still prints a report is worse than one that errors.)
DET="$(cd "$(dirname "$0")" && pwd)/c2pabox.py"
[ -f "$DET" ] || { echo "FATAL: c2pabox.py not found next to this script" >&2; exit 1; }
mkdir -p "$LAB/hls" "$LAB/dash" && cd "$LAB" || exit 1

ffmpeg -nostdin -loglevel error -f lavfi -i "testsrc=size=320x180:rate=15:duration=4" \
  -c:v libx264 -g 15 -pix_fmt yuv420p \
  -movflags "frag_keyframe+empty_moov+default_base_moof" -y frag.mp4 || exit 1
python3 -I "$DET" insert frag.mp4 signed.mp4 manifest

echo "--- A: stream-copy remux";        ffmpeg -nostdin -loglevel error -i signed.mp4 -c copy -movflags "frag_keyframe+empty_moov" -y remux.mp4; echo "   exit=$?"
echo "--- B: HLS, fMP4 segments";       ffmpeg -nostdin -loglevel error -i signed.mp4 -c copy -f hls -hls_segment_type fmp4 -hls_time 1 -hls_list_size 0 -hls_fmp4_init_filename init.mp4 -hls_segment_filename 'hls/seg%d.m4s' -y hls/out.m3u8; echo "   exit=$?"
echo "--- C: DASH";                     ffmpeg -nostdin -loglevel error -i signed.mp4 -c copy -f dash -y dash/out.mpd; echo "   exit=$?"
echo "--- D: MPEG-TS (NOT_CARRIABLE)";  ffmpeg -nostdin -loglevel error -i signed.mp4 -c copy -f mpegts -y out.ts; echo "   exit=$?"

echo; echo "=== SURVIVAL REPORT (three verdicts: PRESENT / STRIPPED / NOT_CARRIABLE) ==="
python3 -I "$DET" detect signed.mp4 remux.mp4 hls/init.mp4 hls/seg0.m4s \
  dash/init-stream0.m4s dash/chunk-stream0-00001.m4s out.ts
echo
echo "=== manifests: does either carry a provenance field? ==="
for f in hls/out.m3u8 dash/out.mpd; do
  [ -f "$f" ] && echo "$f ($(wc -c < "$f") B): $(grep -ic 'c2pa\|provenance\|credential' "$f") provenance tokens"
done
