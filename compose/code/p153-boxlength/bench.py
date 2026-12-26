#!/usr/bin/env python3
"""Pass 153 bench: how many LENGTH fields does a conformant in-place write touch?

Scores 153-P1 / P1a / P1c.  Run:  python3 -I bench.py
"""
import json, struct, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armc

C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corpus")
def rd(n): return open(os.path.join(C, n), "rb").read()
def wr(n, b): open(os.path.join(C, n), "wb").write(b); return os.path.join(C, n)

L1 = armc.annex_e_label(gen_id="produce-0001")
# The PROPAGATOR's merge: elements 4) and 5) of clause 6.1 a) are added to a
# label that already carries 1)-3).  This is the whole point of arm C: a merge,
# not a wholesale replace, and not a second copy.
L2 = armc.annex_e_label(gen_id="produce-0001",
                        prop_svc="globant-cdn", prop_id="propagate-0002")

res = {}

# ---- PNG, the pass-152 baseline -------------------------------------------
png = rd("base.png")
png1, n = armc.png_write_label_inplace(png, L1)
png2, n_png = armc.png_write_label_inplace(png1, L2)
wr("png_merged.png", png2)
got = armc.png_read_label(png2)
res["PNG iTXt"] = {
    "size_fields_rewritten": n_png,
    "ancestors": 0,
    "copies_retained": sum(1 for o,l,t,p in armc.png_chunks(png2)
                           if t == b"iTXt" and p.split(b"\x00",1)[0] == b"AIGC"),
    "merged_ok": json.loads(armc.png_itxt_text(got[2])[3].decode())["AIGC"]["PropagateID"] == "propagate-0002",
}

# ---- JPEG APP1, the middle case -------------------------------------------
jpg = rd("base.jpg")
jpg1, _ = armc.jpeg_write_label_inplace(jpg, L1)
jpg2, n_jpg = armc.jpeg_write_label_inplace(jpg1, L2)
wr("jpg_merged.jpg", jpg2)
gotj = armc.jpeg_read_label(jpg2)
res["JPEG APP1"] = {
    "size_fields_rewritten": n_jpg,
    "ancestors": 0,
    "copies_retained": sum(1 for o,m,l,p in armc.jpeg_segments(jpg2)
                           if m == 0xE1 and p.startswith(armc.JPEG_NS)),
    "merged_ok": json.loads(gotj[2].decode())["AIGC"]["PropagateID"] == "propagate-0002",
    "payload_ceiling_bytes": armc.JPEG_MAX_PAYLOAD,
}
# the ceiling, measured not asserted
try:
    armc.jpeg_write_label_inplace(jpg, "x" * 70000)
    res["JPEG APP1"]["ceiling_enforced"] = False
except OverflowError as e:
    res["JPEG APP1"]["ceiling_enforced"] = True
    res["JPEG APP1"]["ceiling_msg"] = str(e)[:90]

# ---- ISOBMFF, the case nomination 1 is about -------------------------------
mp4 = rd("base.mp4")
mp4_1, n_ins, ins_detail = armc.iso_insert_label(mp4, L1)
wr("mp4_labelled.mp4", mp4_1)
mp4_2, n_mp4, detail = armc.iso_write_label_inplace(mp4_1, L2)
p = wr("mp4_merged.mp4", mp4_2)
gotm = armc.iso_read_label(mp4_2)
res["ISOBMFF moov/udta/uuid"] = {
    "size_fields_rewritten": n_mp4,
    "ancestors": [a[0] for a in detail["ancestors"]],
    "ancestor_detail": detail["ancestors"],
    "delta_bytes": detail["delta"],
    "path": detail["path"],
    "insert_touched": n_ins,
    "copies_retained": sum(1 for o,s,t,h,po,pa in armc.iso_walk(mp4_2)
                           if t == b"uuid" and mp4_2[po:po+16] == armc.AIGC_UUID),
    "merged_ok": json.loads(gotm[4].decode())["AIGC"]["PropagateID"] == "propagate-0002",
}

# Does the result still PARSE as media?  ffprobe is the independent oracle.
def probe(fn):
    r = subprocess.run(["ffprobe","-v","error","-show_entries",
                        "format=format_name,duration","-of","json",
                        os.path.join(C, fn)], capture_output=True, text=True)
    return {"exit": r.returncode, "out": (r.stdout or r.stderr).strip()[:160]}

res["ISOBMFF moov/udta/uuid"]["ffprobe_after"] = probe("mp4_merged.mp4")
res["PNG iTXt"]["ffprobe_after"] = probe("png_merged.png")
res["JPEG APP1"]["ffprobe_after"] = probe("jpg_merged.jpg")

# ---- CONTROL: the naive payload-substitution that 153-P1's falsifier needs --
# Replace the uuid payload WITHOUT touching ancestors.  If this produced a
# valid file, 153-P1 would be refuted.
naive = bytearray(mp4_1)
off, size, hdr, path, old = armc.iso_read_label(mp4_1)
newbody = armc.AIGC_UUID + L2.encode()
naive[off:off+size] = struct.pack(">I", len(newbody)+8) + b"uuid" + newbody
wr("mp4_naive.mp4", bytes(naive))
res["CONTROL naive payload substitution"] = {
    "ancestors_fixed": 0,
    "ffprobe_after": probe("mp4_naive.mp4"),
}
# and the length-preserving variant: pad the new label to the OLD size
pad_target = size - 8 - 16
padded = L2 + " " * (pad_target - len(L2)) if pad_target >= len(L2) else None
res["CONTROL length-preserving substitution"] = {
    "possible": padded is not None,
    "old_payload_capacity": pad_target,
    "new_label_len": len(L2),
    "note": ("the merged label is LONGER than the producer's, so byte-length "
             "preservation requires the producer to have pre-reserved space"),
}
if padded is not None:
    lp = bytearray(mp4_1); lp[off+hdr+16:off+size] = padded.encode()
    wr("mp4_lenpreserve.mp4", bytes(lp))
    res["CONTROL length-preserving substitution"]["ffprobe_after"] = probe("mp4_lenpreserve.mp4")

print(json.dumps(res, indent=2, default=str))
