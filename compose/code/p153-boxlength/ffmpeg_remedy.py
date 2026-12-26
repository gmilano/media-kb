#!/usr/bin/env python3
"""153-P1b: can ffmpeg perform the conformant in-place merge? Measured."""
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armc, strict
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corpus")
P = lambda n: os.path.join(C, n)
L1 = armc.annex_e_label(gen_id="produce-0001")
base = open(P("base.mp4"), "rb").read()
labelled, _, _ = armc.iso_insert_label(base, L1)
open(P("ff_in.mp4"), "wb").write(labelled)

def has_label(fn):
    try: b = open(fn, "rb").read()
    except FileNotFoundError: return None
    r = armc.iso_read_label(b)
    if not r: return {"present": False}
    import json as J
    try: d = J.loads(r[4].decode())["AIGC"]
    except Exception: return {"present": True, "parse": "FAILED"}
    return {"present": True, "ProduceID": d.get("ProduceID"),
            "PropagateID": d.get("PropagateID"),
            "copies": sum(1 for o,s,t,h,po,pa in armc.iso_walk(b)
                          if t == b"uuid" and b[po:po+16] == armc.AIGC_UUID)}

PROFILES = {
 "copy_plain":        ["-c","copy"],
 "copy_map_metadata": ["-c","copy","-map_metadata","0"],
 "copy_movflags_use_metadata": ["-c","copy","-map_metadata","0","-movflags","use_metadata_tags"],
 "copy_faststart":    ["-c","copy","-movflags","+faststart"],
 "reencode":          ["-c:v","libx264","-pix_fmt","yuv420p"],
 "merge_attempt_metadata_flag": ["-c","copy","-map_metadata","0",
                                 "-metadata","AIGC="+armc.annex_e_label(
                                     gen_id="produce-0001",
                                     prop_svc="globant-cdn",
                                     prop_id="propagate-0002")],
}
out = {"input": has_label(P("ff_in.mp4"))}
for name, args in PROFILES.items():
    fn = P(f"ff_{name}.mp4")
    r = subprocess.run(["ffmpeg","-v","error","-y","-i",P("ff_in.mp4")]+args+[fn],
                       capture_output=True, text=True)
    lab = has_label(fn)
    out[name] = {"ffmpeg_exit": r.returncode,
                 "stderr": r.stderr.strip()[:120],
                 "label": lab,
                 "LABEL_SURVIVED": bool(lab and lab.get("present")),
                 "MERGED": bool(lab and lab.get("PropagateID") == "propagate-0002"),
                 "decodes": strict.decoded_hash(fn)["exit"] == 0 if os.path.exists(fn) else False}
print(json.dumps(out, indent=2))
