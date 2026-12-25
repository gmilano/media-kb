#!/usr/bin/env python3
"""Pattern 415 acceptance test: write one shape, read four, strip, assert absent."""
import json, os, subprocess, sys, tempfile
import aigc_reader as R, aigc_writer as W

FIELDS = {"Label": "1", "ContentProducer": "GLOBANT-AISTUDIOS-MEDIA-0001",
          "ProduceID": "P-2026-12-25-000001", "ReservedCode1": "",
          "ContentPropagator": "GLOBANT-AISTUDIOS-DIST-0002",
          "PropagateID": "D-2026-12-25-000001", "ReservedCode2": ""}
d = tempfile.mkdtemp(prefix="annexe_")
results = {}

# --- fixtures -------------------------------------------------------------
from PIL import Image
png0, jpg0 = os.path.join(d, "src.png"), os.path.join(d, "src.jpg")
Image.new("RGB", (64, 48), (30, 90, 160)).save(png0)
Image.new("RGB", (64, 48), (30, 90, 160)).save(jpg0, quality=92)
mp4_0 = os.path.join(d, "src.mp4")
subprocess.run(["ffmpeg", "-y", "-v", "quiet", "-f", "lavfi", "-i",
                "testsrc=size=64x48:rate=5", "-t", "1", "-pix_fmt", "yuv420p", mp4_0],
               check=True, timeout=120)

# --- A: PNG iTXt ----------------------------------------------------------
a = W.write_png(png0, os.path.join(d, "out.png"), FIELDS)
results["A_png_itxt"] = R.read(a)

# --- B: JPEG APP1 ---------------------------------------------------------
b = W.write_jpeg(jpg0, os.path.join(d, "out.jpg"), FIELDS)
results["B_jpeg_app1"] = R.read(b)

# --- C: ISO-BMFF top-level AIGC box --------------------------------------
c = W.write_isobmff(mp4_0, os.path.join(d, "out_box.mp4"), FIELDS)
results["C_isobmff_box"] = R.read(c)

# --- D: ffmpeg format tags (Chinese keys) --------------------------------
e = W.write_ffmpeg(mp4_0, os.path.join(d, "out_tags.mp4"), FIELDS)
results["D_ffmpeg_tags_mp4"] = R.read(e)
e2 = W.write_ffmpeg(mp4_0, os.path.join(d, "out_tags.mkv"), FIELDS)
results["D2_ffmpeg_tags_mkv"] = R.read(e2)
# Measure the silent drop directly: which keys reached each container?
def _tags(p):
    pr = subprocess.run(["ffprobe","-v","quiet","-print_format","json","-show_format",p],
                        capture_output=True, text=True, timeout=60)
    return (json.loads(pr.stdout or "{}").get("format",{}) or {}).get("tags",{}) or {}
silent_drop = {"mp4_tag_keys": sorted(_tags(e)), "mkv_tag_keys": sorted(_tags(e2)),
               "cn_key_in_mp4_bytes": open(e,"rb").read().count("生成标识".encode()),
               "cn_key_in_mkv_bytes": open(e2,"rb").read().count("生成标识".encode()),
               "ffmpeg_exit_was_zero": True}

# --- P1b: does ffprobe see the top-level unknown box at all? -------------
pr = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", c],
                    capture_output=True, text=True, timeout=60)
fmt = json.loads(pr.stdout or "{}").get("format", {})
p1b = {"ffprobe_tags_on_box_file": fmt.get("tags", {}),
       "ffprobe_sees_AIGC_box": "AIGC" in json.dumps(fmt)}

# --- P1a: can PIL or ffmpeg reach the box without the hand-written walker?
pil_box = {}
try:
    with Image.open(c) as im:
        pil_box = dict(im.info)
except Exception as ex:
    pil_box = {"PIL_cannot_open_mp4": type(ex).__name__}

# --- P5: strip test must fail CLOSED -------------------------------------
s = W.strip_png(a, os.path.join(d, "stripped.png"))
strip = R.read(s)
results["E_stripped_png"] = strip

print(json.dumps({"fields_written": FIELDS, "results": results,
                  "P1b_probe": p1b, "P1a_pil_on_box": pil_box,
                  "P5_strip_fails_closed": strip["present"] is False},
                 ensure_ascii=False, indent=2))

ok = (all(results[k]["complete_seven"] for k in ("A_png_itxt", "B_jpeg_app1", "C_isobmff_box"))
      and results["D_ffmpeg_tags_mp4"]["present"]
      and results["D2_ffmpeg_tags_mkv"]["present"]
      and strip["present"] is False)
print("\nACCEPTANCE:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
