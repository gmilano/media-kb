#!/usr/bin/env python3
"""153-P9's refutation, scoped: which of the EIGHT offset-bearing boxes does
this pass's own implementation handle, and which are even present?

c2pa-rs's bmff_io.rs comment, read verbatim through search/code:
  "`iloc`, `stco`, `co64`, `mfro`, `saio`, `sidx`, `tdhd`, and `tfra` elements
   contain absolute file offsets so they need to be adjusted based on whether
   content was added or removed."
"""
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armc
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corpus")
EIGHT = [b"iloc", b"stco", b"co64", b"mfro", b"saio", b"sidx", b"tdhd", b"tfra"]
HANDLED = {b"stco", b"co64"}

# A fragmented/CMAF file is where the OTHER six live. Build one.
frag = os.path.join(C, "frag.mp4")
subprocess.run(["ffmpeg","-loglevel","error","-y","-f","lavfi",
                "-i","testsrc=size=320x240:rate=25","-t","2","-c:v","libx264",
                "-pix_fmt","yuv420p","-movflags",
                "+frag_keyframe+empty_moov", frag], check=True)
dash = os.path.join(C, "dash_init.mp4")
subprocess.run(["ffmpeg","-loglevel","error","-y","-f","lavfi",
                "-i","testsrc=size=320x240:rate=25","-t","2","-c:v","libx264",
                "-pix_fmt","yuv420p","-movflags","+frag_keyframe+empty_moov+skip_sidx+faststart",
                dash], check=True)

out = {"c2pa_rs_adjustment_set": [b.decode() for b in EIGHT],
       "this_pass_handles": sorted(b.decode() for b in HANDLED),
       "coverage": f"{len(HANDLED)}/{len(EIGHT)}"}
for name in ["base.mp4", "tail.mp4", "frag.mp4", "dash_init.mp4"]:
    p = os.path.join(C, name)
    if not os.path.exists(p): continue
    buf = open(p, "rb").read()
    present = {}
    for off, size, typ, hdr, poff, path in armc.iso_walk(buf):
        if typ in EIGHT:
            present.setdefault(typ.decode(), []).append(off)
    unhandled = sorted(set(present) - {b.decode() for b in HANDLED})
    out[name] = {
        "offset_boxes_present": {k: len(v) for k, v in sorted(present.items())},
        "UNHANDLED_BY_THIS_PASS": unhandled,
        "would_this_pass_corrupt_it": bool(unhandled),
    }
print(json.dumps(out, indent=2))
