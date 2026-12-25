#!/usr/bin/env python3
"""Annex E / GB 45438-2025 AIGC implicit-label READER — four containers, one API.

Pattern 415 step 4: "Read all four containers, write one."
Containers: (A) PNG iTXt XMP, (B) JPEG APP1 XMP, (C) ISO-BMFF top-level `AIGC` box,
(D) ffmpeg format-level metadata under Chinese-language keys.

Channel note: the seven key names come from this KB's pass-144 census of Apache-2.0
code (wangzhishou/OneBox), NOT from the standard's text, which is NO_DNS (144-G6).
"""
import json, re, struct, subprocess, sys

KEYS = ["Label", "ContentProducer", "ProduceID", "ReservedCode1",
        "ContentPropagator", "PropagateID", "ReservedCode2"]
NS = "http://www.tc260.org.cn/ns/AIGC/1.0/"
PRODUCER_HALF = {"ContentProducer", "ProduceID", "ReservedCode1"}
PROPAGATOR_HALF = {"ContentPropagator", "PropagateID", "ReservedCode2"}
# Chinese-language keys seen in the ffmpeg shape (clipforge / beacon census, pass 144)
CN_KEYS = {"生成标识": "Label", "内容生成者": "ContentProducer", "生成编号": "ProduceID",
           "内容传播者": "ContentPropagator", "传播编号": "PropagateID"}


def _fields_from_xmp(xmp: str) -> dict:
    """Pull TC260 keys out of an XMP packet, as elements OR as attributes."""
    out = {}
    if not xmp:
        return out
    # Attribute form: TC260:Label="1"  (any prefix bound to the TC260 namespace)
    prefixes = set(re.findall(r'xmlns:([A-Za-z0-9_]+)\s*=\s*"%s"' % re.escape(NS), xmp)) or {"TC260"}
    for p in prefixes:
        for k in KEYS:
            m = re.search(r'\b%s:%s\s*=\s*"([^"]*)"' % (re.escape(p), k), xmp)
            if m:
                out[k] = m.group(1)
            m = re.search(r'<%s:%s[^>]*>(.*?)</%s:%s>' % (re.escape(p), k, re.escape(p), k), xmp, re.S)
            if m:
                out[k] = m.group(1).strip()
        # Envelope rule (OneBox): a JSON blob inside <TC260:AIGC>, NOT double-wrapped.
        m = re.search(r'<%s:AIGC[^>]*>(.*?)</%s:AIGC>' % (re.escape(p), re.escape(p)), xmp, re.S)
        if m:
            body = m.group(1).strip()
            try:
                j = json.loads(body)
                if isinstance(j, dict):
                    if set(j.keys()) == {"AIGC"} and isinstance(j["AIGC"], dict):
                        j = j["AIGC"]          # tolerate the shape OneBox forbids
                        out["_double_wrapped"] = True
                    out.update({k: v for k, v in j.items() if k in KEYS})
            except json.JSONDecodeError:
                for k in KEYS:
                    m2 = re.search(r'<%s:%s[^>]*>(.*?)</%s:%s>' % (re.escape(p), k, re.escape(p), k), body, re.S)
                    if m2:
                        out[k] = m2.group(1).strip()
    return out


def read_png(path) -> dict:
    """(A) PNG iTXt, keyword XML:com.adobe.xmp. PIL exposes it in .info."""
    from PIL import Image
    with Image.open(path) as im:
        if im.format != "PNG":
            return {}
        xmp = im.info.get("XML:com.adobe.xmp") or im.info.get("xmp") or ""
        if isinstance(xmp, bytes):
            xmp = xmp.decode("utf-8", "replace")
    return _fields_from_xmp(xmp)


def read_jpeg(path) -> dict:
    """(B) JPEG APP1. PIL's getxmp() needs defusedxml; read the segment ourselves."""
    data = open(path, "rb").read()
    xmp = ""
    i = 2
    while i < len(data) - 4:
        if data[i] != 0xFF:
            i += 1
            continue
        marker, seglen = data[i + 1], struct.unpack(">H", data[i + 2:i + 4])[0]
        if marker == 0xE1:
            seg = data[i + 4:i + 2 + seglen]
            if seg.startswith(b"http://ns.adobe.com/xap/1.0/\x00"):
                xmp += seg.split(b"\x00", 1)[1].decode("utf-8", "replace")
        if marker == 0xDA:
            break
        i += 2 + seglen
    return _fields_from_xmp(xmp)


def read_isobmff(path) -> dict:
    """(C) ISO-BMFF top-level `AIGC` box. Hand-written: length+fourcc chain.

    No Python imaging/AV library exposes an UNRECOGNISED top-level box, so this
    walker is the irreducible part of the reader.
    """
    out, f = {}, open(path, "rb")
    try:
        off, end = 0, None
        f.seek(0, 2); end = f.tell(); f.seek(0)
        while off < end:
            f.seek(off)
            hdr = f.read(8)
            if len(hdr) < 8:
                break
            size, fourcc = struct.unpack(">I", hdr[:4])[0], hdr[4:8]
            hdrlen = 8
            if size == 1:                      # 64-bit largesize
                size = struct.unpack(">Q", f.read(8))[0]; hdrlen = 16
            elif size == 0:                    # extends to EOF
                size = end - off
            if size < hdrlen:
                break
            if fourcc == b"AIGC":
                body = f.read(size - hdrlen)
                try:
                    j = json.loads(body.decode("utf-8", "replace").strip("\x00").strip())
                    if isinstance(j, dict):
                        if set(j.keys()) == {"AIGC"} and isinstance(j["AIGC"], dict):
                            j = j["AIGC"]; out["_double_wrapped"] = True
                        out.update({k: v for k, v in j.items() if k in KEYS})
                except json.JSONDecodeError:
                    out.update(_fields_from_xmp(body.decode("utf-8", "replace")))
            off += size
    finally:
        f.close()
    return out


def read_ffmpeg(path) -> dict:
    """(D) Format-level tags, including Chinese-language key names."""
    try:
        p = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json",
                            "-show_format", path], capture_output=True, text=True, timeout=60)
        tags = (json.loads(p.stdout or "{}").get("format", {}) or {}).get("tags", {}) or {}
    except Exception:
        return {}
    out = {}
    for k, v in tags.items():
        kk = k.split(":")[-1]
        if kk in KEYS:
            out[kk] = v
        elif kk in CN_KEYS:
            out[CN_KEYS[kk]] = v
        elif kk.lower() in ("aigc", "tc260", "comment", "description"):
            try:
                j = json.loads(v)
                if isinstance(j, dict):
                    if set(j.keys()) == {"AIGC"} and isinstance(j["AIGC"], dict):
                        j = j["AIGC"]; out["_double_wrapped"] = True
                    out.update({kk2: v2 for kk2, v2 in j.items() if kk2 in KEYS})
            except (json.JSONDecodeError, TypeError):
                out.update(_fields_from_xmp(v))
    return out


READERS = {"png_itxt": read_png, "jpeg_app1": read_jpeg,
           "isobmff_box": read_isobmff, "ffmpeg_tags": read_ffmpeg}


def read(path) -> dict:
    """Run every reader; report the field, its container, and its conformance."""
    found, where = {}, []
    for name, fn in READERS.items():
        try:
            got = fn(path)
        except Exception as e:
            got = {}
            where.append(f"{name}:ERROR:{type(e).__name__}")
            continue
        if {k for k in got if k in KEYS}:
            where.append(name)
            for k, v in got.items():
                found.setdefault(k, v)
    present = {k for k in found if k in KEYS}
    return {
        "path": path, "present": bool(present), "containers": where,
        "fields": {k: found[k] for k in KEYS if k in found},
        "label": found.get("Label"),
        "label_in_domain": found.get("Label") in ("1", "2", "3") if "Label" in found else None,
        "producer_half": sorted(PRODUCER_HALF & present),
        "propagator_half": sorted(PROPAGATOR_HALF & present),
        "complete_seven": sorted(present) == sorted(KEYS),
        "double_wrapped": bool(found.get("_double_wrapped")),
        "missing": [k for k in KEYS if k not in present],
    }


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(json.dumps(read(p), ensure_ascii=False, indent=2))
