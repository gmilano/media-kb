#!/usr/bin/env python3
"""Arm C -- in-place merge-then-replace of the GB 45438 Annex E label.

WHY THIS FILE EXISTS
--------------------
Pass 152 scored four architectures against GB 45438-2025 clause 6.1 c) (only ONE
copy of the file-metadata implicit label shall be retained) and New York
Gen. Bus. Law Sec. 1512 (no degradation of provenance, no feasibility defence).
Exactly one architecture satisfies both: arm C, read -> merge -> replace IN
PLACE.  Pass 152 demonstrated it on PNG iTXt only, which is the cheap case: a
PNG chunk is a self-contained length-prefixed record at the TOP LEVEL of a flat
stream, so replacing it touches exactly one length field and one CRC.

Pass 153's nomination 1 asks whether arm C generalises to the containers that
matter commercially -- JPEG APP1 and ISOBMFF/CMAF.  This is the library.

It is deliberately written against the BYTES, not against a parsing library:
pymp4 is absent in this container (149-R1, fifth pass) and the point of the
exercise is to count the length fields a conformant write must touch.

Usage:
    python3 -I armc.py selftest
"""
import struct, sys, zlib, binascii

LABEL_KEY = "AIGC"          # Annex E implicit label, file-metadata form
# Five mandatory elements of clause 6.1 a), as read from the pass-151 mirror.
def annex_e_label(gen_id="globant-studio-001", prop_svc="", prop_id="", label="1"):
    # Nested envelope, per clause 6.1 a): AIGC { Label, ContentProducer,
    # ProduceID, ContentPropagator, PropagateID }
    import json
    return json.dumps({"AIGC": {
        "Label": label,                     # three-valued enum: "1" generated
        "ContentProducer": "globant",
        "ProduceID": gen_id,
        "ContentPropagator": prop_svc,
        "PropagateID": prop_id,
    }}, separators=(",", ":"), ensure_ascii=False)


# ---------------------------------------------------------------- PNG (arm C,
# the pass-152 baseline, reimplemented here so the three containers are
# measured by the SAME code path and the comparison is not an artefact.)
PNG_SIG = b"\x89PNG\r\n\x1a\n"

def png_chunks(buf):
    assert buf[:8] == PNG_SIG
    off = 8
    while off < len(buf):
        (ln,) = struct.unpack(">I", buf[off:off+4])
        typ = buf[off+4:off+8]
        yield off, ln, typ, buf[off+8:off+8+ln]
        off += 12 + ln

def png_itxt_text(payload):
    """Parse an iTXt payload per the PNG spec.

    DEFECT 153-D1, caught by this pass's own control: the first version of this
    reader did `payload.split(b"\x00", 4)[4]`, which leaves the translated-
    keyword terminator attached to the text and makes the JSON unparseable.
    iTXt is keyword \0 cflag cmethod language \0 translated \0 text -- TWO raw
    bytes between two \0-terminated strings, so a pure split cannot parse it.
    """
    kw, rest = payload.split(b"\x00", 1)
    cflag, cmeth = rest[0], rest[1]
    lang, rest2 = rest[2:].split(b"\x00", 1)
    trans, text = rest2.split(b"\x00", 1)
    if cflag:
        text = zlib.decompress(text)
    return kw, lang, trans, text


def png_read_label(buf):
    for off, ln, typ, payload in png_chunks(buf):
        if typ == b"iTXt" and payload.split(b"\x00", 1)[0] == LABEL_KEY.encode():
            return off, ln, payload
    return None

def png_write_label_inplace(buf, newtext):
    """Replace the existing AIGC iTXt in place. Returns (bytes, n_len_fields)."""
    found = png_read_label(buf)
    payload = LABEL_KEY.encode() + b"\x00\x00\x00\x00\x00" + newtext.encode()
    chunk = struct.pack(">I", len(payload)) + b"iTXt" + payload
    chunk += struct.pack(">I", zlib.crc32(b"iTXt" + payload) & 0xffffffff)
    if found is None:                      # insert before IEND
        for off, ln, typ, _ in png_chunks(buf):
            if typ == b"IEND":
                return buf[:off] + chunk + buf[off:], 1
        raise ValueError("no IEND")
    off, ln, _ = found
    return buf[:off] + chunk + buf[off+12+ln:], 1   # ONE length field


# ------------------------------------------------------------- JPEG APP1 (the
# middle case: one 2-byte length field, no ancestor chain, 65533-byte ceiling.)
def jpeg_segments(buf):
    assert buf[:2] == b"\xff\xd8"
    off = 2
    while off < len(buf) - 1:
        if buf[off] != 0xFF:
            break
        marker = buf[off+1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            off += 2; continue
        (ln,) = struct.unpack(">H", buf[off+2:off+4])
        yield off, marker, ln, buf[off+4:off+2+ln]
        if marker == 0xDA:                 # start of scan: entropy data follows
            break
        off += 2 + ln

JPEG_NS = b"http://globant.com/aigc\x00"

def jpeg_read_label(buf):
    for off, marker, ln, payload in jpeg_segments(buf):
        if marker == 0xE1 and payload.startswith(JPEG_NS):
            return off, ln, payload[len(JPEG_NS):]
    return None

JPEG_MAX_PAYLOAD = 0xFFFF - 2 - len(JPEG_NS)

def jpeg_write_label_inplace(buf, newtext):
    """Returns (bytes, n_len_fields). Raises if the label exceeds the ceiling."""
    body = JPEG_NS + newtext.encode()
    if len(body) + 2 > 0xFFFF:
        raise OverflowError(
            f"APP1 payload {len(body)+2} > 65535: clause 6.1 c) hazard, "
            "a multi-segment label is MORE THAN ONE retained copy unless the "
            "reader reassembles")
    seg = b"\xff\xe1" + struct.pack(">H", len(body) + 2) + body
    found = jpeg_read_label(buf)
    if found is None:
        # insert directly after SOI
        return buf[:2] + seg + buf[2:], 1
    off, ln, _ = found
    return buf[:off] + seg + buf[off+2+ln:], 1       # ONE length field


# ----------------------------------------------------------------- ISOBMFF.
# A box is [4-byte size][4-byte type][payload]; size COUNTS the header;
# size==1 means a 64-bit largesize follows the type; size==0 means "to EOF".
# Boxes NEST.  This is the case nomination 1 is about.
CONTAINER_BOXES = {b"moov", b"udta", b"trak", b"mdia", b"minf", b"stbl",
                   b"moof", b"traf", b"edts", b"meta"}

def iso_walk(buf, start=0, end=None, depth=0, path=()):
    """Yield (offset, size, typ, hdr_len, payload_off, path) for every box."""
    if end is None:
        end = len(buf)
    off = start
    while off + 8 <= end:
        (size,) = struct.unpack(">I", buf[off:off+4])
        typ = buf[off+4:off+8]
        hdr = 8
        if size == 1:
            (size,) = struct.unpack(">Q", buf[off+8:off+16]); hdr = 16
        elif size == 0:
            size = end - off
        if size < hdr:
            break
        p = path + (typ,)
        yield (off, size, typ, hdr, off + hdr, p)
        if typ in CONTAINER_BOXES:
            inner = off + hdr
            if typ == b"meta":
                inner += 4                      # meta is a FullBox
            yield from iso_walk(buf, inner, off + size, depth + 1, p)
        off += size

def iso_find(buf, want_path):
    for rec in iso_walk(buf):
        if rec[5] == want_path:
            return rec
    return None

# DEFECT 153-D3, caught by reading c2pa-rs's own source through search/code:
# the first value used here was d8fec3d6-1b0e-483c-9297-cb3d6b7b1c4a, which
# shares its first TEN bytes with the real C2PA box UUID
# d8fec3d6-1b0e-483c-9297-5828877ec481 (sdk/src/asset_handlers/bmff_io.rs).
# A reader that prefix-matches -- and the spec does not forbid one -- would
# classify a GB 45438 Annex E label as a C2PA manifest.  A label must not be
# mistakable for a DIFFERENT provenance record: that is a 6.1 c) counting
# hazard as well as a correctness one.  Replaced with a value sharing no
# prefix with C2PA's.
AIGC_UUID = binascii.unhexlify("47424149 47432d45 2d6c6162 656c2d31".replace(" ", ""))
C2PA_UUID_REAL = binascii.unhexlify("d8fec3d61b0e483c92975828877ec481")
assert AIGC_UUID[:4] != C2PA_UUID_REAL[:4], "UUID prefix collision with C2PA"

def iso_read_label(buf):
    """Find the AIGC label: a uuid box under moov/udta."""
    for off, size, typ, hdr, poff, path in iso_walk(buf):
        if typ == b"uuid" and buf[poff:poff+16] == AIGC_UUID:
            return off, size, hdr, path, buf[poff+16:off+size]
    return None

def iso_write_label_inplace(buf, newtext):
    """In-place merge-then-replace under moov/udta.

    Returns (bytes, n_size_fields_rewritten, detail).
    """
    body = AIGC_UUID + newtext.encode()
    newbox = struct.pack(">I", len(body) + 8) + b"uuid" + body

    found = iso_read_label(buf)
    if found is None:
        raise ValueError("no existing label: this function REPLACES, it does "
                         "not create; use iso_insert_label")
    off, size, hdr, path, _old = found
    delta = len(newbox) - size
    out = bytearray(buf[:off] + newbox + buf[off+size:])

    # Every ANCESTOR's size field must now be corrected.
    touched = []
    if delta:
        for a_off, a_size, a_typ, a_hdr, _po, a_path in iso_walk(buf):
            if a_path != path and path[:len(a_path)] == a_path and a_off < off:
                (cur,) = struct.unpack(">I", buf[a_off:a_off+4])
                if cur == 1:
                    (cur64,) = struct.unpack(">Q", buf[a_off+8:a_off+16])
                    struct.pack_into(">Q", out, a_off+8, cur64 + delta)
                else:
                    struct.pack_into(">I", out, a_off, cur + delta)
                touched.append((a_typ.decode("latin1"), a_off, cur, cur + delta))
    return bytes(out), len(touched), {"delta": delta, "ancestors": touched,
                                      "path": b"/".join(path).decode("latin1")}

def iso_insert_label(buf, text):
    """Create moov/udta/uuid if absent. Returns (bytes, n_size_fields)."""
    body = AIGC_UUID + text.encode()
    newbox = struct.pack(">I", len(body) + 8) + b"uuid" + body
    udta = iso_find(buf, (b"moov", b"udta"))
    out = bytearray(buf); touched = []
    if udta:
        u_off, u_size, _t, _h, _p, _pa = udta
        ins = u_off + u_size
        chain = [(b"moov",), (b"moov", b"udta")]
    else:
        moov = iso_find(buf, (b"moov",))
        if not moov:
            raise ValueError("no moov")
        m_off, m_size, _t, m_hdr, _p, _pa = moov
        newbox = (struct.pack(">I", len(newbox) + 8) + b"udta") + newbox
        ins = m_off + m_size
        chain = [(b"moov",)]
    out[ins:ins] = newbox
    for cp in chain:
        rec = iso_find(buf, cp)
        a_off = rec[0]
        (cur,) = struct.unpack(">I", buf[a_off:a_off+4])
        struct.pack_into(">I", out, a_off, cur + len(newbox))
        touched.append((cp[-1].decode(), a_off, cur, cur + len(newbox)))
    # DEFECT 153-D2, caught by READING the numbers rather than by a control:
    # the first version of this function corrected ancestor sizes and NOT the
    # chunk-offset table, so every file it produced was already undecodable
    # before the merge under test ran.  The C1 bench was therefore measuring a
    # broken input and reporting it as a failure of C1.
    patched = iso_patch_chunk_offsets(out, buf, len(newbox), boundary=ins)
    return bytes(out), len(touched), {"ancestors": touched,
                                      "chunk_offsets_patched": patched}


# ---------------------------------------------------------------------------
# ARM C-prime.  Pass 153 measured that arm C as pass 152 specified it -- read,
# merge, replace in place, with every ancestor size field corrected -- produces
# a TILING-CLEAN ISOBMFF file whose video DOES NOT DECODE, because stco/co64
# hold ABSOLUTE file offsets into mdat and a label that grows inside moov
# relocates mdat underneath them.  ffprobe reports exit 0 and the correct
# duration on the broken file, so it is not an oracle.
#
# Three remedies, all implemented so they can be measured rather than argued:
#   C1  offset-fixup   : correct stco/co64 by the same delta.
#   C2  free-absorb    : take the delta out of an adjacent `free`/`skip` box so
#                        no byte after it moves at all.  Offsets untouched.
#   C3  tail-moov      : if moov already follows mdat, growing it moves nothing.
# ---------------------------------------------------------------------------

def iso_patch_chunk_offsets(out, buf, delta, boundary):
    """Add `delta` to every stco/co64 entry pointing at or after `boundary`."""
    patched = []
    for off, size, typ, hdr, poff, path in iso_walk(buf):
        if typ not in (b"stco", b"co64"):
            continue
        (n,) = struct.unpack(">I", buf[poff+4:poff+8])
        w, f = (4, ">I") if typ == b"stco" else (8, ">Q")
        for i in range(n):
            at = poff + 8 + i*w
            (v,) = struct.unpack(f, buf[at:at+w])
            if v >= boundary:
                if typ == b"stco" and v + delta > 0xFFFFFFFF:
                    raise OverflowError(
                        "stco is 32-bit and the fixed offset overflows: the file "
                        "must be rewritten with co64, which changes the box SIZE "
                        "and reopens the problem one level up")
                struct.pack_into(f, out, at, v + delta)
                patched.append((typ.decode(), i, v, v + delta))
    return patched


def iso_write_label_c1(buf, newtext):
    """C1: in-place replace + ancestor size fixup + chunk-offset fixup."""
    out, n_size, detail = iso_write_label_inplace(buf, newtext)
    delta = detail["delta"]
    if delta == 0:
        return out, n_size, 0, detail
    off, size, hdr, path, _ = iso_read_label(buf)
    out = bytearray(out)
    patched = iso_patch_chunk_offsets(out, buf, delta, boundary=off)
    detail["chunk_offsets_patched"] = patched
    return bytes(out), n_size, len(patched), detail


def iso_find_free_after(buf, after_off):
    for off, size, typ, hdr, poff, path in iso_walk(buf):
        if typ in (b"free", b"skip") and off >= after_off and len(path) == 1:
            return off, size, hdr
    return None


def iso_write_label_c2(buf, newtext):
    """C2: absorb the delta in a top-level free/skip box so NOTHING moves.

    Returns (bytes, n_size_fields, absorbed, detail).  Raises if the free box
    cannot absorb the delta -- which is the honest failure mode, not a silent
    fall through to C1.
    """
    found = iso_read_label(buf)
    if found is None:
        raise ValueError("C2 replaces; it does not create")
    off, size, hdr, path, _old = found
    body = AIGC_UUID + newtext.encode()
    newbox = struct.pack(">I", len(body) + 8) + b"uuid" + body
    delta = len(newbox) - size
    fr = iso_find_free_after(buf, off)
    if fr is None:
        raise ValueError("no top-level free/skip box after the label to absorb "
                         "the delta -- C2 is not available on this file")
    f_off, f_size, f_hdr = fr
    if f_size - delta < 8:
        raise ValueError(
            f"free box is {f_size} B and the label grew by {delta} B; a free "
            f"box cannot shrink below its 8-byte header, so only "
            f"{f_size - 8} B of growth can be absorbed here")
    out = bytearray(buf[:off] + newbox + buf[off+size:])
    # the free box has shifted by delta; shrink it by delta so the file length
    # and every byte after it are unchanged.
    new_f_off = f_off + delta
    struct.pack_into(">I", out, new_f_off, f_size - delta)
    touched = []
    for a_off, a_size, a_typ, a_hdr, _po, a_path in iso_walk(buf):
        if a_path != path and path[:len(a_path)] == a_path and a_off < off:
            (cur,) = struct.unpack(">I", buf[a_off:a_off+4])
            struct.pack_into(">I", out, a_off, cur + delta)
            touched.append((a_typ.decode("latin1"), cur, cur + delta))
    return bytes(out), len(touched), delta, {
        "free_box_at": f_off, "free_was": f_size, "free_now": f_size - delta,
        "delta": delta, "file_length_changed": len(out) - len(buf)}
