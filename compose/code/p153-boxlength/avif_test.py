#!/usr/bin/env python3
"""The seventh box: does this pass's propagator corrupt an AVIF?

AVIF is ISOBMFF with an `iloc` (item location) box, the FIRST of the eight
offset-bearing boxes c2pa-rs adjusts and one of the SIX this pass does not.
If the propagator corrupts an AVIF, the 2/8 gap is not theoretical.
"""
import os, sys, json, struct, subprocess, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armc, strict
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corpus")
P = lambda n: os.path.join(C, n)
L1 = armc.annex_e_label(gen_id="produce-0001")
L2 = armc.annex_e_label(gen_id="produce-0001", prop_svc="globant-cdn",
                        prop_id="propagate-0002")

src = open(P("test.avif"), "rb").read()
boxes = [(t.decode('latin1'), o, s) for o,s,t,h,po,pa in armc.iso_walk(src) if len(pa) <= 2]

def decode_png(path):
    out = P("_dec.png")
    r = subprocess.run(["ffmpeg","-v","error","-y","-i",path,out],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return {"exit": r.returncode, "stderr": r.stderr.strip()[:160], "sha256": None}
    return {"exit": 0, "stderr": "",
            "sha256": hashlib.sha256(open(out,"rb").read()).hexdigest()[:16]}

base_dec = decode_png(P("test.avif"))

report = {"avif_box_tree": boxes, "baseline_decode": base_dec,
          "iloc_present": any(b[0] == "iloc" for b in boxes)}

# AVIF has no moov, so the propagator's moov/udta path does not exist.  That is
# itself the answer to part of the question.
try:
    lab, n, det = armc.iso_insert_label(src, L1)
    open(P("avif_labelled.avif"),"wb").write(lab)
    report["insert"] = {"succeeded": True, "detail": str(det)[:200],
                        "decode": decode_png(P("avif_labelled.avif"))}
except Exception as e:
    report["insert"] = {"succeeded": False,
                        "error": f"{type(e).__name__}: {e}",
                        "meaning": "the propagator's moov/udta path does not exist in "
                                   "AVIF: a still-image ISOBMFF has meta/iloc, not moov. "
                                   "It REFUSES rather than corrupts -- which is the "
                                   "correct failure, but it means arm C as built covers "
                                   "VIDEO ISOBMFF only, not the still-image profile."}

# What WOULD break: simulate inserting bytes before the iloc-referenced extents.
iloc = None
for o,s,t,h,po,pa in armc.iso_walk(src):
    if t == b"iloc":
        iloc = (o,s,h,po)
if iloc:
    o,s,h,po = iloc
    ver = src[po]
    report["iloc"] = {"offset": o, "size": s, "version": ver,
                      "note": "iloc holds base_offset + extent_offset per item; "
                              "inserting any byte before those extents invalidates "
                              "them exactly as stco was invalidated, and this pass's "
                              "propagator does not touch iloc."}
    # demonstrate: splice 25 bytes of padding after ftyp and show the decode break
    ftyp_end = next(o2+s2 for o2,s2,t2,h2,p2,pa2 in armc.iso_walk(src) if t2==b"ftyp")
    pad = b"\x00\x00\x00\x19free" + b"\x00"*17
    spliced = src[:ftyp_end] + pad + src[ftyp_end:]
    open(P("avif_spliced.avif"),"wb").write(spliced)
    report["control_insert_25B_before_extents"] = {
        "bytes_added": len(pad),
        "tiling_clean": not strict.tiling_errors(spliced),
        "decode": decode_png(P("avif_spliced.avif")),
        "interpretation": "a STRUCTURALLY VALID insertion that no size-field fixup "
                          "repairs, because the broken reference is in iloc",
    }
print(json.dumps(report, indent=2, default=str))
