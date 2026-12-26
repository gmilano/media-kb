#!/usr/bin/env python3
"""
p152 ARCHITECTURE MATRIX -- the four ways to attach a propagator label, scored against
BOTH in-force instruments at once:
  CN  GB 45438-2025 cl. 6.1 c): exactly ONE copy retained.
  US-NY  S6954--A § 1512: shall not delete, disassociate or DEGRADE provenance data
         "in whole or in part"  (NO technical-feasibility defence).
"""
import sys, os, json, struct, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from singlecopy_gate import (png_chunks, png_build, itxt_chunk, itxt_payloads,
                             XMP_KEYWORD, PRODUCER_LABEL, PROPAGATOR_LABEL)
from xmp_aigc import build, extract_aigc_json

HERE = os.path.dirname(os.path.abspath(__file__)); INP = os.path.join(HERE,"input")
producer_png = open(os.path.join(INP,"arm_a_producer_only.png"),"rb").read()

# element keys of clause 6.1 a): 1)-3) producer, 4)-5) propagator
PRODUCER_KEYS   = ["Label","ContentProducer","ProduceID"]
PROPAGATOR_KEYS = ["ContentPropagator","PropagateID"]
ALL_FIVE        = PRODUCER_KEYS + PROPAGATOR_KEYS

# ARM D: naive in-place overwrite -- propagator writes ONLY its own elements
PROPAGATOR_ONLY = json.dumps({"ContentPropagator":"Example Platform Co",
                              "PropagateID":"PLT-7731-AB"}, ensure_ascii=False)

def replace_in_place(png, payload):
    out=[]
    for ctype, body, crc in png_chunks(png):
        if ctype==b"iTXt" and body.partition(b"\x00")[0]==XMP_KEYWORD:
            out.append(itxt_chunk(XMP_KEYWORD, build(payload)))
        else: out.append((ctype,body,crc))
    return png_build(out)

def append_second(png, payload):
    ch = png_chunks(png)
    return png_build(ch[:-1] + [itxt_chunk(XMP_KEYWORD, build(payload))] + ch[-1:])

ARMS = {
  "A  producer only (no propagator)":        producer_png,
  "B  post-packager sidecar (passes 148-150)": append_second(producer_png, PROPAGATOR_LABEL),
  "C  in-place MERGE then replace":          replace_in_place(producer_png, PROPAGATOR_LABEL),
  "D  in-place NAIVE overwrite":             replace_in_place(producer_png, PROPAGATOR_ONLY),
}

print(f"{'architecture':<42} {'copies':<8} {'CN 6.1c)':<10} {'producer elems kept':<21} {'NY 1512'}")
print("-"*98)
rows=[]
for name, png in ARMS.items():
    payloads = itxt_payloads(png, XMP_KEYWORD)
    n = len(payloads)
    merged = " ".join(extract_aigc_json(p) or "" for p in payloads)
    kept = sum(1 for k in PRODUCER_KEYS if k in merged)
    cn  = "PASS" if n==1 else f"FAIL ({n})"
    # §1512: provenance data must not be degraded in whole or in part -> every producer
    # element present before must still be present after.
    ny  = "PASS" if kept==len(PRODUCER_KEYS) else f"FAIL ({kept}/{len(PRODUCER_KEYS)})"
    five = sum(1 for k in ALL_FIVE if k in merged)
    print(f"{name:<42} {n:<8} {cn:<10} {str(kept)+'/'+str(len(PRODUCER_KEYS)):<21} {ny}")
    rows.append((name,n,cn,ny,five))

print()
both = [r[0] for r in rows if r[2]=="PASS" and r[3]=="PASS"]
print(f"Architectures satisfying BOTH instruments: {len(both)} of {len(rows)}")
for b in both: print("   ->", b)
print()
for name,n,cn,ny,five in rows:
    print(f"{name:<42} elements of clause 6.1 a) present: {five}/5")
