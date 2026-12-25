#!/usr/bin/env bash
# p150 — THE DEFAULT-NAME GATE
# Question (pass 150 nomination 1 / `150-P1`): pass 149 proved a byte-identical CMAF init segment
# validates as `Trusted` named `.mp4` and returns `type is unsupported` named `.m4s`, and that `.m4s`
# is what ffmpeg's DASH muxer calls it BY DEFAULT. Is that an INDUSTRY default or an ffmpeg outlier?
#
# METHOD RULE, sealed before the first search: "by default" means the packaging command passed NO
# init-segment naming flag. Any arm that needs a naming flag to produce output is NOT a default and is
# reported as its own verdict class, never folded into a yes/no.
#
# Run from this directory. Idempotent: rebuilds its own workspace, never rm -rf's anything above it.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
LAB="${LAB_DIR:?set LAB_DIR to a writable workspace outside the repository}"
BENTO="${BENTO_DIR:?set BENTO_DIR to the Bento4 source tree}"
SHAKA="${SHAKA_BIN:?set SHAKA_BIN to the shaka-packager binary}"

mkdir -p "$LAB"
cd "$LAB" || exit 1
rm -rf ff gpac bento shaka
mkdir -p ff gpac bento shaka

# ---- source asset: made here, so every arm packages the SAME bytes -------------------------------
if [ ! -f src.mp4 ]; then
  ffmpeg -nostdin -v error -y \
    -f lavfi -i testsrc=size=320x240:rate=30:duration=8 \
    -f lavfi -i sine=frequency=440:duration=8 \
    -c:v libx264 -preset ultrafast -g 30 -keyint_min 30 -sc_threshold 0 -pix_fmt yuv420p \
    -c:a aac -b:a 64k -movflags +faststart src.mp4 || { echo "SOURCE_BUILD_FAILED"; exit 1; }
fi
echo "SOURCE sha256 $(sha256sum src.mp4 | cut -c1-16)  bytes $(stat -c%s src.mp4)"
echo

report () { # $1 = arm label, $2 = directory
  local arm="$1" dir="$2"
  local init seg
  # An INIT segment is the file that carries ftyp+moov and NO moof. Classify by BOX CONTENT,
  # not by guessing from the name -- the name is the thing under test (147-R4: classify before counting).
  init=""
  while IFS= read -r f; do
    [ -f "$f" ] || continue
    if ffprobe -v error -show_entries format=format_name -of csv=p=0 "$f" >/dev/null 2>&1 \
       && head -c 2048 "$f" | grep -qa 'moov' && ! head -c 2048 "$f" | grep -qa 'moof'; then
      init="$f"; break
    fi
  done < <(find "$dir" -type f ! -name '*.mpd' ! -name '*.m3u8' | sort)
  seg="$(find "$dir" -type f ! -name '*.mpd' ! -name '*.m3u8' | sed -n '2p')"
  if [ -z "$init" ]; then
    echo "$arm :: NO_INIT_SEGMENT_IDENTIFIED"
  else
    echo "$arm :: init=$(basename "$init")  ext=${init##*.}  bytes=$(stat -c%s "$init")"
  fi
  echo "$arm :: files: $(find "$dir" -type f | sed "s|$dir/||" | sort | tr '\n' ' ')"
  echo
}

# ---- ARM 1: ffmpeg, the pass-149 control. NO -init_seg_name passed. ------------------------------
ffmpeg -nostdin -v error -y -i src.mp4 -c copy -f dash ff/manifest.mpd 2>ff/err.txt
echo "ffmpeg exit=$?  (NO -init_seg_name flag passed)"
report "FFMPEG" ff

# ---- ARM 2: GPAC MP4Box. NO -segment-name passed. ------------------------------------------------
MP4Box -dash 4000 -profile dashavc264:live -out gpac/manifest.mpd src.mp4 >gpac/log.txt 2>&1
echo "MP4Box exit=$?  (NO -segment-name flag passed)"
report "GPAC" gpac

# ---- ARM 3: Bento4 mp4dash. NO --init-segment / --media-segment naming passed. -------------------
"$BENTO/cmakebuild/mp4fragment" src.mp4 bento/frag.mp4 >bento/frag.log 2>&1
echo "mp4fragment exit=$?"
PATH="$BENTO/cmakebuild:$PATH" python3 "$BENTO/Source/Python/utils/mp4dash" \
  --no-split -f -o bento/out bento/frag.mp4 >bento/log.txt 2>&1
echo "mp4dash(--no-split) exit=$?"
PATH="$BENTO/cmakebuild:$PATH" python3 "$BENTO/Source/Python/utils/mp4dash" \
  -f -o bento/split bento/frag.mp4 >bento/log2.txt 2>&1
echo "mp4dash(split, the DEFAULT) exit=$?  (NO naming flag passed)"
report "BENTO4" bento/split

# ---- ARM 4: shaka-packager. Probed for whether a DEFAULT EXISTS AT ALL. --------------------------
# First: no naming flag whatsoever. If this fails, shaka has NO default and that is the finding.
"$SHAKA" "in=src.mp4,stream=video" "in=src.mp4,stream=audio" \
  --mpd_output shaka/manifest.mpd >shaka/log_nodefault.txt 2>&1
echo "shaka(no naming flag at all) exit=$?"
sed -n '1,4p' shaka/log_nodefault.txt
# Second: segment_template ONLY, to see whether an init name is DERIVED or must be given.
"$SHAKA" "in=src.mp4,stream=video,segment_template=shaka/v-\$Number\$.m4s" \
  --mpd_output shaka/manifest2.mpd >shaka/log_tmplonly.txt 2>&1
echo "shaka(segment_template only, no init_segment) exit=$?"
sed -n '1,4p' shaka/log_tmplonly.txt
report "SHAKA" shaka
