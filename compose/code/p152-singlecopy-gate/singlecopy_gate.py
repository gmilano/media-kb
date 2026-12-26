#!/usr/bin/env python3
"""
p152 SINGLE-COPY GATE -- does this KB's own recommended post-packager architecture
produce TWO copies of the GB 45438-2025 clause 6.1 c) file-metadata implicit label?

Clause 6.1 c), read from the mirror pass 151 committed
(compose/code/p151-diagnostic-gate/corpus/GB45438-2025_pdftotext_mirror.md, line 411):
    c) 人工智能生成合成的内容文件中,应仅保留一份文件元数据隐式标识。
    "in an AI-generated synthetic content file, only ONE COPY of the file-metadata
     implicit label shall be retained."

Run from the published location. Real PNG, real iTXt chunks, real CRCs -- not string logic.
"""
import struct, zlib, sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xmp_aigc import build, extract_aigc_json

XMP_KEYWORD = b"XML:com.adobe.xmp"   # the keyword the Kotlin's own KDoc names for PNG iTXt

# ---------- minimal, correct PNG reader/writer (chunk level) ----------
PNG_SIG = b"\x89PNG\r\n\x1a\n"

def png_chunks(data: bytes):
    assert data[:8] == PNG_SIG, "not a PNG"
    off, out = 8, []
    while off < len(data):
        (ln,) = struct.unpack(">I", data[off:off+4])
        ctype = data[off+4:off+8]
        body  = data[off+8:off+8+ln]
        (crc,) = struct.unpack(">I", data[off+8+ln:off+12+ln])
        out.append((ctype, body, crc))
        off += 12 + ln
    return out

def png_build(chunks) -> bytes:
    out = bytearray(PNG_SIG)
    for ctype, body, _ in chunks:
        out += struct.pack(">I", len(body)) + ctype + body
        out += struct.pack(">I", zlib.crc32(ctype + body) & 0xFFFFFFFF)
    return bytes(out)

def itxt_chunk(keyword: bytes, text: str) -> tuple:
    # iTXt: keyword \0 compflag(0) compmethod(0) langtag \0 translated \0 text(utf-8)
    body = keyword + b"\x00" + b"\x00" + b"\x00" + b"" + b"\x00" + b"" + b"\x00" + text.encode("utf-8")
    return (b"iTXt", body, zlib.crc32(b"iTXt" + body) & 0xFFFFFFFF)

def itxt_payloads(data: bytes, keyword: bytes):
    """Every iTXt payload whose keyword matches. This is the COPY COUNTER."""
    found = []
    for ctype, body, _ in png_chunks(data):
        if ctype != b"iTXt":
            continue
        kw, _, rest = body.partition(b"\x00")
        if kw != keyword:
            continue
        # skip compflag, compmethod, langtag\0, translated\0
        rest = rest[2:]
        _, _, rest = rest.partition(b"\x00")
        _, _, rest = rest.partition(b"\x00")
        found.append(rest.decode("utf-8", "replace"))
    return found

def crc_ok(data: bytes) -> bool:
    return all(zlib.crc32(c + b) & 0xFFFFFFFF == crc for c, b, crc in png_chunks(data))

# ---------- the two labels ----------
# Clause 6.1 a) elements 1)-3) are the PRODUCER's; 4)-5) are the PROPAGATOR's.
PRODUCER_LABEL = json.dumps({
    "Label": "1",                              # 1) 生成合成标签要素
    "ContentProducer": "Globant AI Studios",   # 2) 生成合成服务提供者要素
    "ProduceID": "GLB-2026-12-26-0001",        # 3) 内容制作编号要素
}, ensure_ascii=False)

PROPAGATOR_LABEL = json.dumps({
    "Label": "1",
    "ContentProducer": "Globant AI Studios",
    "ProduceID": "GLB-2026-12-26-0001",
    "ContentPropagator": "Example Platform Co", # 4) 内容传播服务提供者要素
    "PropagateID": "PLT-7731-AB",               # 5) 内容传播编号要素
}, ensure_ascii=False)

def main():
    inp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input")
    base = open(os.path.join(inp, "base.png"), "rb").read()
    results = {}

    # --- ARM A: producer only (this is the CONTROL: it must be exactly ONE copy) ---
    producer_png = png_build(
        png_chunks(base)[:1] + [itxt_chunk(XMP_KEYWORD, build(PRODUCER_LABEL))] + png_chunks(base)[1:]
    )
    open(os.path.join(inp, "arm_a_producer_only.png"), "wb").write(producer_png)
    a = itxt_payloads(producer_png, XMP_KEYWORD)
    results["arm_a_copies"] = len(a)
    results["arm_a_crc_ok"] = crc_ok(producer_png)
    results["arm_a_read"] = extract_aigc_json(a[0]) if a else None

    # --- ARM B: producer THEN post-packager propagator, the architecture of passes 148-150.
    #     The propagator is a SECOND WRITER that attaches its label after packaging. It calls
    #     build() -- the only permissive Annex E writer catalogued -- which has no existence
    #     check and no update-in-place branch, so it emits a WHOLE new packet.
    ch = png_chunks(producer_png)
    propagated = png_build(ch[:-1] + [itxt_chunk(XMP_KEYWORD, build(PROPAGATOR_LABEL))] + ch[-1:])
    open(os.path.join(inp, "arm_b_producer_plus_propagator.png"), "wb").write(propagated)
    b = itxt_payloads(propagated, XMP_KEYWORD)
    results["arm_b_copies"] = len(b)
    results["arm_b_crc_ok"] = crc_ok(propagated)

    # CONTROL: both copies must be independently well-formed, or "two copies" is an artefact
    # of a malformed write rather than a conformance finding.
    results["arm_b_both_parse"] = all(extract_aigc_json(p) is not None for p in b)
    results["arm_b_payloads_differ"] = len(set(b)) == len(b)

    # What the catalogued READER returns when two copies are present:
    reads = [extract_aigc_json(p) for p in b]
    results["arm_b_reader_sees"] = reads[0] if reads else None
    results["arm_b_reader_masks_second"] = (len(b) > 1 and reads[0] != reads[-1])

    # Does the READER have any way to report a duplicate? Port is faithful; the Kotlin
    # uses .find() (first match) on both regexes and returns String? -- a single value.
    results["reader_can_report_duplicate"] = False

    # --- ARM C: the conformant alternative -- propagator UPDATES IN PLACE (one copy) ---
    ch = png_chunks(producer_png)
    updated = []
    for ctype, body, crc in ch:
        if ctype == b"iTXt" and body.partition(b"\x00")[0] == XMP_KEYWORD:
            updated.append(itxt_chunk(XMP_KEYWORD, build(PROPAGATOR_LABEL)))
        else:
            updated.append((ctype, body, crc))
    updated_png = png_build(updated)
    open(os.path.join(inp, "arm_c_update_in_place.png"), "wb").write(updated_png)
    c = itxt_payloads(updated_png, XMP_KEYWORD)
    results["arm_c_copies"] = len(c)
    results["arm_c_crc_ok"] = crc_ok(updated_png)
    results["arm_c_has_all_five"] = all(k in (extract_aigc_json(c[0]) or "") for k in
        ["Label", "ContentProducer", "ProduceID", "ContentPropagator", "PropagateID"]) if c else False

    print(json.dumps(results, ensure_ascii=False, indent=2))

    print("\n--- VERDICT ---")
    print(f"clause 6.1 c) requires exactly 1 retained copy.")
    print(f"  ARM A producer only ............ {results['arm_a_copies']} copy  -> {'CONFORMANT' if results['arm_a_copies']==1 else 'NON-CONFORMANT'}")
    print(f"  ARM B post-packager propagator . {results['arm_b_copies']} copies -> {'CONFORMANT' if results['arm_b_copies']==1 else 'NON-CONFORMANT'}")
    print(f"  ARM C update-in-place .......... {results['arm_c_copies']} copy  -> {'CONFORMANT' if results['arm_c_copies']==1 else 'NON-CONFORMANT'}")

if __name__ == "__main__":
    main()
