#!/usr/bin/env bash
# pass 148 — one-command reproduction of the preservation experiment.
# Needs: ffmpeg, cargo/rustc, python3, git. No network except the two clones.
set -euo pipefail
WORK="${1:-/tmp/p148repro}"; mkdir -p "$WORK"; cd "$WORK"

[ -d c2pa-rs ] || git clone --depth 1 https://github.com/contentauth/c2pa-rs.git
cd c2pa-rs
# The timestamp authority is unreachable behind an egress proxy; sign without it.
sed '/^tsa_url = "http/d' sdk/tests/fixtures/test_settings.toml > sdk/examples/probe_settings.toml
cp "$(dirname "$0")/carriage_probe.rs" sdk/examples/carriage_probe.rs
grep -q carriage_probe sdk/Cargo.toml || printf '\n[[example]]\nname = "carriage_probe"\nrequired-features = ["file_io"]\n' >> sdk/Cargo.toml
cargo build --release --features file_io --example carriage_probe
PROBE="$PWD/target/release/examples/carriage_probe"
cd "$WORK"

ffmpeg -loglevel error -y -f lavfi -i testsrc=size=320x240:rate=24:duration=2 \
       -f lavfi -i "sine=frequency=440:duration=2" \
       -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart src.mp4

"$PROBE" sign src.mp4 signed.mp4
echo "== 1. signed original =="        ; "$PROBE" verify signed.mp4 | grep validation_state

BOXES="$(dirname "$0")/boxes.py"
python3 -I "$BOXES" extract signed.mp4 manifest.box

# The packaging step. ffmpeg stands in for any packager: it exits 0 and drops the box.
ffmpeg -loglevel error -y -i signed.mp4 -c copy -movflags +faststart repacked.mp4
echo "== 2. after repackage =="       ; "$PROBE" verify repacked.mp4 | head -1

# Exactly what the 87-line shaka-packager patch does: put the box back, verbatim.
python3 -I "$BOXES" insert repacked.mp4 manifest.box preserved.mp4
echo "== 3. preserved verbatim =="    ; "$PROBE" verify preserved.mp4 | grep validation_state

# CONTROL: the surgery alone must change nothing.
python3 -I "$BOXES" insert repacked.mp4 manifest.box /dev/null 2>/dev/null || true
echo "== 4. control (no repackage) =="
python3 - "$BOXES" <<'PY'
import io, sys, subprocess
sys.path.insert(0, __import__("os").path.dirname(sys.argv[1]))
import boxes
d = io.open("signed.mp4", "rb").read()
for off, size, typ, hdr in boxes.walk(d):
    if typ == "uuid":
        io.open("stripped.mp4", "wb").write(d[:off] + d[off + size:]); break
PY
python3 -I "$BOXES" insert stripped.mp4 manifest.box reinserted.mp4
cmp signed.mp4 reinserted.mp4 && echo "   surgery is lossless (byte-identical)"
"$PROBE" verify reinserted.mp4 | grep validation_state

echo
echo "EXPECTED: 1=Valid  2=no JUMBF data found  3=Invalid (bmffHash.mismatch)  4=Valid"
