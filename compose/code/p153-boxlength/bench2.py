#!/usr/bin/env python3
"""Pass 153 bench 2: which ISOBMFF architecture actually survives a DECODE?

The oracle is the decoded frame hash, not ffprobe's exit status.
"""
import json, os, sys, subprocess, struct, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armc, strict

C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corpus")
def P(n): return os.path.join(C, n)
L1 = armc.annex_e_label(gen_id="produce-0001")
L2 = armc.annex_e_label(gen_id="produce-0001", prop_svc="globant-cdn",
                        prop_id="propagate-0002")

base = open(P("base.mp4"), "rb").read()
BASE_HASH = strict.decoded_hash(P("base.mp4"))["sha256"]
labelled, n_ins, ins_det = armc.iso_insert_label(base, L1)

results = {"BASELINE base.mp4 decoded sha256": BASE_HASH}

def score(tag, data, extra=None):
    fn = P(f"c_{tag}.mp4"); open(fn, "wb").write(data)
    d = strict.decoded_hash(fn)
    probe = subprocess.run(["ffprobe","-v","error","-show_entries",
                            "format=duration","-of","csv=p=0", fn],
                           capture_output=True, text=True)
    lab = armc.iso_read_label(data)
    import json as J
    merged = False
    if lab:
        try: merged = J.loads(lab[4].decode())["AIGC"]["PropagateID"] == "propagate-0002"
        except Exception: merged = False
    results[tag] = {
        "bytes": len(data),
        "tiling_clean": not strict.tiling_errors(data),
        "label_copies": sum(1 for o,s,t,h,po,pa in armc.iso_walk(data)
                            if t == b"uuid" and data[po:po+16] == armc.AIGC_UUID),
        "label_merged": merged,
        "ffprobe_exit": probe.returncode,
        "ffprobe_duration": probe.stdout.strip(),
        "decode_exit": d["exit"],
        "decode_bytes": d["bytes"],
        "decode_sha256": d["sha256"],
        "DECODE_MATCHES_BASELINE": d["sha256"] == BASE_HASH and d["exit"] == 0,
    }
    if extra: results[tag].update(extra)

# --- arm C exactly as pass 152 specified it (size fixup only) --------------
armC, n_sz, det = armc.iso_write_label_inplace(labelled, L2)
score("armC_size_fixup_only", armC,
      {"size_fields_rewritten": n_sz, "chunk_offsets_patched": 0,
       "note": "pass 152's recommendation, built to spec"})

# --- C1: + chunk-offset fixup ----------------------------------------------
c1, n_sz1, n_off, det1 = armc.iso_write_label_c1(labelled, L2)
score("C1_offset_fixup", c1,
      {"size_fields_rewritten": n_sz1, "chunk_offsets_patched": n_off,
       "offset_detail": det1.get("chunk_offsets_patched")})

# --- C2: free-box absorption -----------------------------------------------
try:
    c2, n_sz2, absorbed, det2 = armc.iso_write_label_c2(labelled, L2)
    score("C2_free_absorb", c2, {"size_fields_rewritten": n_sz2,
                                 "chunk_offsets_patched": 0, "detail": det2})
except Exception as e:
    results["C2_free_absorb"] = {"AVAILABLE": False, "reason": str(e)}

# --- C3: tail-moov (moov after mdat) ---------------------------------------
subprocess.run(["ffmpeg","-loglevel","error","-y","-f","lavfi",
                "-i","testsrc=size=320x240:rate=25","-t","2","-c:v","libx264",
                "-pix_fmt","yuv420p", P("tail.mp4")], check=True)
tail = open(P("tail.mp4"), "rb").read()
order = [t.decode('latin1') for o,s,t,h,po,pa in armc.iso_walk(tail) if len(pa)==1]
tail_base_hash = strict.decoded_hash(P("tail.mp4"))["sha256"]
tl, _, tl_det = armc.iso_insert_label(tail, L1)
c3, n_sz3, det3 = armc.iso_write_label_inplace(tl, L2)
fn = P("c_C3_tail_moov.mp4"); open(fn,"wb").write(c3)
d3 = strict.decoded_hash(fn)
results["C3_tail_moov"] = {
    "top_level_box_order": order,
    "moov_after_mdat": order.index("moov") > order.index("mdat") if "mdat" in order else None,
    "bytes": len(c3),
    "tiling_clean": not strict.tiling_errors(c3),
    "size_fields_rewritten": n_sz3,
    "chunk_offsets_patched": 0,
    "decode_exit": d3["exit"], "decode_sha256": d3["sha256"],
    "DECODE_MATCHES_ITS_OWN_BASELINE": d3["sha256"] == tail_base_hash and d3["exit"] == 0,
    "tail_baseline_sha256": tail_base_hash,
}
print(json.dumps(results, indent=2, default=str))
