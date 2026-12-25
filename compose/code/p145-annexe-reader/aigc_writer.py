#!/usr/bin/env python3
"""Write the Annex E field in ONE shape, per Pattern 415 ("write one, read four").

The canonical write shape chosen here is the XMP packet with the seven keys as
ATTRIBUTES on a single <TC260:AIGC/> element, not double-wrapped. Both party
halves are populated: a propagator-blind writer is the defect pass 144 measured.
"""
import json, struct, subprocess, sys
from aigc_reader import KEYS, NS

XMP_TMPL = (
    '<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>'
    '<x:xmpmeta xmlns:x="adobe:ns:meta/">'
    '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
    '<rdf:Description rdf:about="" xmlns:TC260="%s" %s/>'
    '</rdf:RDF></x:xmpmeta><?xpacket end="w"?>'
)


def packet(fields: dict) -> str:
    attrs = " ".join('TC260:%s="%s"' % (k, fields[k]) for k in KEYS if k in fields)
    return XMP_TMPL % (NS, attrs)


def write_png(src, dst, fields):
    from PIL import Image
    from PIL.PngImagePlugin import PngInfo
    meta = PngInfo()
    meta.add_itxt("XML:com.adobe.xmp", packet(fields), zip=False)
    with Image.open(src) as im:
        im.save(dst, "PNG", pnginfo=meta)
    return dst


def write_jpeg(src, dst, fields):
    """Splice an APP1 XMP segment in directly after SOI."""
    data = open(src, "rb").read()
    body = b"http://ns.adobe.com/xap/1.0/\x00" + packet(fields).encode("utf-8")
    seg = b"\xff\xe1" + struct.pack(">H", len(body) + 2) + body
    open(dst, "wb").write(data[:2] + seg + data[2:])
    return dst


def write_isobmff(src, dst, fields):
    """Append a top-level `AIGC` box carrying the JSON object (single-wrapped)."""
    body = json.dumps({k: fields[k] for k in KEYS if k in fields},
                      ensure_ascii=False).encode("utf-8")
    box = struct.pack(">I", len(body) + 8) + b"AIGC" + body
    open(dst, "wb").write(open(src, "rb").read() + box)
    return dst


def write_ffmpeg(src, dst, fields):
    """Format-level tags under the Chinese-language key names.

    🔴 MEASURED pass 145: the mov/mp4 muxer SILENTLY DROPS arbitrary tag keys.
    The Chinese-language keys and a bare `AIGC` key never reach an MP4 at all and
    ffmpeg still exits 0 — the keys are absent from the container bytes. Only the
    standard tag vocabulary survives there, so for ISO-BMFF outputs the JSON must
    ride in a standard key (`comment`). Matroska preserves arbitrary keys verbatim.
    Hence: container-aware, and never trust this shape without reading it back.
    """
    cn = {"生成标识": "Label", "内容生成者": "ContentProducer",
          "生成编号": "ProduceID", "内容传播者": "ContentPropagator",
          "传播编号": "PropagateID"}
    blob = json.dumps({k: fields[k] for k in KEYS if k in fields}, ensure_ascii=False)
    args = ["ffmpeg", "-y", "-v", "quiet", "-i", src, "-c", "copy"]
    for cnk, k in cn.items():
        if k in fields:
            args += ["-metadata", "%s=%s" % (cnk, fields[k])]
    args += ["-metadata", "AIGC=" + blob]
    # MP4-safe channel: a standard key the muxer will not discard.
    args += ["-metadata", "comment=" + blob, dst]
    subprocess.run(args, check=True, timeout=120)
    return dst


def strip_png(src, dst):
    """The remover's path, per rsfree/qwen2api: drop the XMP iTXt chunk entirely.
    Reimplemented from the documented behaviour — the repo has NO LICENCE (do not vendor)."""
    from PIL import Image
    with Image.open(src) as im:
        im.save(dst, "PNG")          # re-save without pnginfo => XMP gone
    return dst


if __name__ == "__main__":
    print(packet(json.loads(sys.argv[1])))
